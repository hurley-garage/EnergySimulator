class GraphView:

    def __init__(self, canvas, experiment):

        self.canvas = canvas
        self.experiment = experiment



    def draw(self):

        left = 350
        bottom = 450

        width = 350
        height = 120


        self.canvas.create_text(
            left + width / 2,
            bottom - height - 25,
            text="Energy vs Mirror Angle",
            font=("Arial", 11, "bold")
        )


        self.canvas.create_line(
            left,
            bottom,
            left + width,
            bottom,
            width=2
        )


        self.canvas.create_line(
            left,
            bottom,
            left,
            bottom - height,
            width=2
        )


        if len(self.experiment.history) < 2:

            return


        max_energy = max(
            item["energy"]
            for item in self.experiment.history
        )


        if max_energy == 0:

            max_energy = 1


        points = []


        for item in self.experiment.history:

            x = (
                left +
                item["angle"] / 180 *
                width
            )


            y = (
                bottom -
                item["energy"] / max_energy *
                height
            )


            points.append(
                (x, y)
            )


        for i in range(len(points)-1):

            self.canvas.create_line(
                points[i],
                points[i+1],
                fill="blue",
                width=2
            )


        for point in points:

            self.canvas.create_oval(
                point[0]-3,
                point[1]-3,
                point[0]+3,
                point[1]+3,
                fill="red"
            )