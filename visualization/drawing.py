import math


class Drawing:

    def __init__(self, canvas, experiment):

        self.canvas = canvas
        self.experiment = experiment


    def draw(self):

        light_x = 70
        light_y = 170


        self.canvas.create_oval(
            50,
            150,
            90,
            190,
            fill="yellow"
        )


        self.canvas.create_text(
            70,
            210,
            text="Laser"
        )


        mirror_x = 350
        mirror_y = 170


        incoming_angle = math.radians(
            self.experiment.light.angle
        )


        incoming_length = 300


        self.canvas.create_line(
            mirror_x - math.cos(incoming_angle) * incoming_length,
            mirror_y + math.sin(incoming_angle) * incoming_length,
            mirror_x,
            mirror_y,
            fill="orange",
            width=3
        )


        length = 80


        angle = math.radians(
            self.experiment.mirror.angle
        )


        self.canvas.create_line(
            mirror_x,
            mirror_y,
            mirror_x + math.cos(angle) * length,
            mirror_y - math.sin(angle) * length,
            width=5,
            fill="blue"
        )


        self.canvas.create_text(
            mirror_x - 15,
            mirror_y - 15,
            text=f"{self.experiment.mirror.angle:.1f}°"
        )


        print(
            "DRAW BEAM ANGLE:",
            self.experiment.beam_angle
        )


        if self.experiment.beam_angle is not None:

            beam = math.radians(
                self.experiment.beam_angle
            )


            self.canvas.create_line(
                mirror_x,
                mirror_y,
                mirror_x + math.cos(beam) * 300,
                mirror_y - math.sin(beam) * 300,
                fill="red",
                width=8
            )


        color = (
            "red"
            if self.experiment.target.hit
            else
            "green"
        )


        self.canvas.create_rectangle(
            self.experiment.target.x,
            self.experiment.target.y,
            self.experiment.target.x +
            self.experiment.target.width,
            self.experiment.target.y +
            self.experiment.target.height,
            fill=color
        )


        self.canvas.create_text(
            self.experiment.target.x +
            self.experiment.target.width / 2,
            self.experiment.target.y +
            self.experiment.target.height + 20,
            text="Target"
        )


        # Horizontal demo legend

        legend_y = 275


        self.canvas.create_text(
            80,
            legend_y,
            text="Legend:",
            font=("Arial", 11, "bold")
        )


        self.canvas.create_line(
            150,
            legend_y,
            190,
            legend_y,
            fill="orange",
            width=3
        )

        self.canvas.create_text(
            260,
            legend_y,
            text="Incoming Laser"
        )


        self.canvas.create_line(
            390,
            legend_y,
            430,
            legend_y,
            fill="red",
            width=3
        )

        self.canvas.create_text(
            510,
            legend_y,
            text="Reflected Beam"
        )


        self.canvas.create_line(
            650,
            legend_y,
            700,
            legend_y,
            fill="blue",
            width=5
        )

        self.canvas.create_text(
            790,
            legend_y,
            text="Mirror Angle"
        )