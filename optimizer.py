import time


class Optimizer:

    def __init__(self, experiment):

        self.experiment = experiment

        self.best_result = None



    def run_scan(self, interaction, callback=None, delay=0):

        print()
        print("==============================")
        print(" Optimization Scan")
        print("==============================")

        self.best_result = None


        step = int(
            self.experiment.mirror.step
        )

        if step < 1:
            step = 1


        for angle in range(0, 181, step):

            self.experiment.mirror.angle = angle


            self.experiment.run(
                interaction
            )


            scan_energy = (
                self.experiment.measurement.received_energy
            )


            result = {

                "angle": angle,

                "energy": scan_energy

            }


            if (
                self.best_result is None
                or
                scan_energy > self.best_result["energy"]
            ):

                self.best_result = result



            if callback:

                callback({

                    "complete": False,

                    "testing_angle": angle,

                    "current_energy": scan_energy,

                    "best_angle": self.best_result["angle"],

                    "best_energy": self.best_result["energy"]

                })


            if delay > 0:

                time.sleep(delay)



        # Move mirror to winning position

        self.experiment.mirror.angle = (
            self.best_result["angle"]
        )


        # Run the real final experiment

        self.experiment.run(
            interaction
        )


        final_energy = (
            self.experiment.measurement.received_energy
        )


        self.experiment.optimization_result = {

            "angle": self.best_result["angle"],

            "energy": final_energy

        }


        if callback:

            callback({

                "complete": True,

                "testing_angle": self.best_result["angle"],

                "current_energy": final_energy,

                "best_angle": self.best_result["angle"],

                "best_energy": final_energy

            })


        print()

        print(
            "Best Angle:",
            self.best_result["angle"]
        )

        print(
            "Best Energy:",
            final_energy
        )

        print()