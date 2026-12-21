class Experiment:

    def __init__(self, light, mirror, target):

        self.light = light
        self.mirror = mirror
        self.target = target

        self.result = "Not Run"

        self.beam_angle = None

        self.reflection = None

        self.measurement = None

        self.run_number = 0

        self.history = []

        self.optimization_result = None


    def describe(self):

        print("Experiment")
        print("------------------------")
        print()

        self.light.describe()
        print()

        self.mirror.describe()
        print()

        self.target.describe()



    def run(self, interaction):

        self.run_number += 1


        print()

        print("==============================")
        print(
            " Experiment Run #",
            self.run_number
        )
        print("==============================")
        print()


        result = interaction.execute(self)

        self.beam_angle = result


        total_energy = 0

        final_result = False


        if self.measurement:

            hit = self.measurement.evaluate(self)

            if hit:

                total_energy = (
                    self.measurement.received_energy
                )

                final_result = True



        self.result = final_result


        record = {

            "run": self.run_number,

            "angle": self.mirror.angle,

            "energy": total_energy,

            "hit": final_result

        }


        self.history.append(record)


        print("Result")

        print(
            "Run:",
            self.run_number
        )

        print(
            "Mirror Angle:",
            self.mirror.angle
        )

        print(
            "Mirror Step:",
            self.mirror.step
        )

        print(
            "Energy Received:",
            round(total_energy, 2)
        )

        print(
            "Target Hit:",
            self.result
        )

        print()

        print("==============================")
        print()