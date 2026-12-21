class Interaction:

    def __init__(self, name):
        self.name = name

    def execute(self, experiment):

        difference = abs(experiment.light.angle - experiment.mirror.angle)

        if difference <= 20:
            experiment.result = "TARGET RECEIVED ENERGY"
        else:
            experiment.result = "TARGET MISSED"

        print()
        print("Interaction :", self.name)
        print("Difference  :", difference)
        print("Result      :", experiment.result)