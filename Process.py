class Process:
    def __init__(self, PNumber, *args):
        self.PNumber = PNumber
        num_resources = len(args) // 2

        # Allocation resources
        self.Alloc_Resources = list(args[:num_resources])

        # Request resources
        self.Req_Resources = list(args[num_resources:])

        self.Is_Finished = False
