class LightSource:

    def __init__(
        self,
        name,
        power,
        angle,
        x,
        y,
        divergence=0.1
    ):

        self.name = name

        self.power = power

        self.angle = angle

        self.divergence = divergence

        self.x = x
        self.y = y


    def describe(self):

        print("Light Source:")
        print(" Name:", self.name)
        print(" Power:", self.power)
        print(" Angle:", self.angle)
        print(" Divergence:", self.divergence)
        print(
            " Position:",
            self.x,
            self.y
        )