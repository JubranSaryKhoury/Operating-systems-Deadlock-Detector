# Jubran Khoury 1201264
# OS Third programming Task

import pandas as pd
from Process import Process

# Method to read both the Allocation_Matrix and the Request_Matrix, since they have the same form.
def read_csv(file_path):
    df = pd.read_csv(file_path, index_col=0)
    numeric_array = df.values

    return numeric_array

# Method to just read the Available_vector, since it has different shape from both the Allocation_Matrix and the Request_Matrix.
def read_available_vector(file_path):
    df = pd.read_csv(file_path)
    available_vector = df.values

    return available_vector

Allocation_File_Path = "Allocation.csv"
Request_File_Path = "Request.csv"
Available_File_Path = "Available.csv"

# Call the function to get the numbers from the files and store them in the matrices as shown
Allocation_Matrix = read_csv(Allocation_File_Path)
Request_Matrix = read_csv(Request_File_Path)
Available_vector = read_available_vector(Available_File_Path)

print("----------------------------------")
print("Allocation Matrix:")
print(Allocation_Matrix)
print("\n")
print("Request Matrix:")
print(Request_Matrix)
print("\n")
print("Available Vector:")
print(Available_vector)
print("----------------------------------")

# Method to Verify the dimensions
def Verify_Dimensions(Allocation_Matrix, Request_Matrix, Available_vector):
    # Check if Allocation_Matrix and Request_Matrix have the same number of columns
    if Allocation_Matrix.shape[1] != Request_Matrix.shape[1]:
        print("Error: Allocation_Matrix and Request_Matrix must have the same number of columns.")
        return False

    # Check if Available_vector has the same number of columns as Allocation_Matrix
    if Available_vector.shape[1] != Allocation_Matrix.shape[1]:
        print("Error: Available_vector columns must equal the number of columns in Allocation_Matrix.")
        return False

    # Check if Available_vector has the same number of columns as Request_Matrix
    if Available_vector.shape[1] != Request_Matrix.shape[1]:
        print("Error: Available_vector columns must equal the number of columns in Request_Matrix.")
        return False

    return True

# if the dimensions are valid (Verified) , then the algorithm is applied , else it will not be applied
if Verify_Dimensions(Allocation_Matrix, Request_Matrix, Available_vector):
    print("[Dimensions are valid]")

    # get the number of Processes in the file
    Number_Of_Processes = Allocation_Matrix.shape[0]
    Processes = []

    for i in range(Number_Of_Processes):
        process_args = Allocation_Matrix[i].tolist() + Request_Matrix[i].tolist()
        Processes.append(Process(i + 1, *process_args))

    # To store the processes that have been finished 
    Finished_Processes = []

    # To store the Unfinished processes
    Unfinished_Processes = Processes  # Start with all processes as unfinished

    # To store the set of finished processes in the previous iteration
    prev_finished_set = set()

    # Counter to check for deadlock
    deadlock_counter = 0

    while Unfinished_Processes:
        newly_finished_processes = []

        for P in Unfinished_Processes:
            # Check if the process is already finished
            if P.Is_Finished:
                continue

            # Check if the request is available
            if all(req <= available for req, available in zip(P.Req_Resources, Available_vector[0])):
                # Release allocated resources
                for i in range(len(P.Alloc_Resources)):
                    Available_vector[0][i] += P.Alloc_Resources[i]
                    P.Alloc_Resources[i] = 0

                P.Is_Finished = True
                newly_finished_processes.append(P)

        # Remove newly finished processes from the list of unfinished processes
        Unfinished_Processes = [P for P in Unfinished_Processes if P not in newly_finished_processes]

        # Add newly finished processes to the list of finished processes
        Finished_Processes.extend(newly_finished_processes)

        # -----------------------------------------------------------------------------------
        # The idea is
        # If the previous finished set is equal to the current finished set
        # Then, there is a possible of a deadlock, because the program treverse the set again and no news
        # So, if the program keep treverse the same set it will enter an infinite loop
        # So, this is the condition to break out of the infinite loop,
        # Then, after break out of the loop if all processes has finished then there is no deadlock
        # else if there are processes that have not finished then we can say that there is a deadlock.
        # -----------------------------------------------------------------------------------

        # Check for deadlock by comparing finished sets
        current_finished_set = set(Finished_Processes)
        if current_finished_set == prev_finished_set:
            deadlock_counter += 1
        else:
            deadlock_counter = 0

        # Update the set of finished processes from the current iteration
        prev_finished_set = current_finished_set

        # Break from the loop if no progress is being made
        if deadlock_counter >= len(Processes):
            break

    # If all have been finished, then no deadlock (the number of Processes In SafeState == number of processes)
    if len(Finished_Processes) == Number_Of_Processes:
        print("[No Deadlock Detected]")
        print("Safe State Sequence:")
        for P in Finished_Processes:
            print("P" + str(P.PNumber))

    else:  # Some processes have not been finished
        Unfinished_Processes = [P for P in Processes if not P.Is_Finished]

        if Unfinished_Processes:  # If there are processes that have not been finished
            print("[Deadlock Detected]")
            print("List of the processes that are deadlocked:")

            for P in Unfinished_Processes:
                print("P" + str(P.PNumber))

else:  # Dimensions are not valid -> error (The algorithm will not be applied)
    print("[Dimensions are not valid]")
