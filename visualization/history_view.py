class HistoryView:

    def __init__(self, canvas, experiment):

        self.canvas = canvas
        self.experiment = experiment


    def draw(self):

        self.canvas.create_text(
            850,
            300,
            text="Experiment History",
            font=("Arial", 11, "bold")
        )


        y = 330


        for item in self.experiment.history[-8:]:

            status = (
                "HIT"
                if item["hit"]
                else
                "MISS"
            )


            self.canvas.create_text(
                850,
                y,
                text=(
                    f"Run {item['run']} "
                    f"Angle {item['angle']:.0f}° "
                    f"Energy {item['energy']:.1f} "
                    f"{status}"
                ),
                anchor="w"
            )


            y += 18