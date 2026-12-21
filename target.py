class Target:

    def __init__(self, name, x, y):

        self.name = name

        self.x = x
        self.y = y

        self.width = 70
        self.height = 100

        self.hit = False


    def describe(self):

        print("Target:")
        print(" Name:", self.name)
        print(
            " Position:",
            self.x,
            self.y
        )
        print(
            " Size:",
            self.width,
            self.height
        )