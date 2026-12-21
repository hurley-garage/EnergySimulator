class Mirror:

    def __init__(
        self,
        name,
        angle,
        x,
        y,
        step=5,
        efficiency=0.80
    ):
        self.name = name
        self.angle = angle
        self.step = step
        self.x = x
        self.y = y
        self.efficiency = efficiency  # Reflectivity (alpha), 0.0 to 1.0

    @property
    def absorption(self):
        """Fraction of incident light absorbed as heat (1 - reflectivity)."""
        return max(0.0, 1.0 - self.efficiency)

    def describe(self):
        print("Mirror:")
        print(" Name:", self.name)
        print(" Angle:", self.angle)
        print(" Step:", self.step)
        print(" Efficiency (Reflectivity):", self.efficiency * 100, "%")
        print(" Absorption (Heat):", self.absorption * 100, "%")
