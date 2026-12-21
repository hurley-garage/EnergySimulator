import tkinter as tk


print("LOADED visualization/light_controls.py")


class LightControls:

    def __init__(
        self,
        parent,
        experiment,
        update_callback,
        angle_callback
    ):

        self.experiment = experiment
        self.update_callback = update_callback
        self.angle_callback = angle_callback


        self.frame = tk.LabelFrame(
            parent,
            text="Experiment Setup"
        )

        self.frame.pack(
            side=tk.TOP,
            padx=10,
            pady=5
        )


        tk.Label(
            self.frame,
            text="Power"
        ).grid(
            row=0,
            column=0
        )


        self.power_slider = tk.Scale(
            self.frame,
            from_=0,
            to=200,
            orient=tk.HORIZONTAL,
            command=self.update_power
        )

        self.power_slider.set(
            experiment.light.power
        )

        self.power_slider.grid(
            row=0,
            column=1
        )


        self.power_value = tk.Label(
            self.frame,
            text=f"{experiment.light.power:.0f}"
        )

        self.power_value.grid(
            row=0,
            column=2
        )


        tk.Label(
            self.frame,
            text="Laser Angle"
        ).grid(
            row=1,
            column=0
        )


        self.angle_slider = tk.Scale(
            self.frame,
            from_=0,
            to=180,
            orient=tk.HORIZONTAL,
            command=self.update_angle
        )

        self.angle_slider.set(
            experiment.light.angle
        )

        self.angle_slider.grid(
            row=1,
            column=1
        )


        self.angle_value = tk.Label(
            self.frame,
            text=f"{experiment.light.angle:.0f}°"
        )

        self.angle_value.grid(
            row=1,
            column=2
        )


        tk.Label(
            self.frame,
            text="Mirror Angle"
        ).grid(
            row=2,
            column=0
        )


        self.mirror_slider = tk.Scale(
            self.frame,
            from_=0,
            to=180,
            orient=tk.HORIZONTAL,
            command=self.update_mirror_angle
        )

        self.mirror_slider.set(
            experiment.mirror.angle
        )

        self.mirror_slider.grid(
            row=2,
            column=1
        )


        self.mirror_value = tk.Label(
            self.frame,
            text=f"{experiment.mirror.angle:.0f}°"
        )

        self.mirror_value.grid(
            row=2,
            column=2
        )


        tk.Label(
            self.frame,
            text="Optimization Step"
        ).grid(
            row=3,
            column=0
        )


        self.step_slider = tk.Scale(
            self.frame,
            from_=1,
            to=20,
            orient=tk.HORIZONTAL,
            command=self.update_step
        )

        self.step_slider.set(
            experiment.mirror.step
        )

        self.step_slider.grid(
            row=3,
            column=1
        )


        self.step_value = tk.Label(
            self.frame,
            text=f"{experiment.mirror.step}"
        )

        self.step_value.grid(
            row=3,
            column=2
        )

        tk.Label(
            self.frame,
            text="Mirror Reflectivity"
        ).grid(
            row=4,
            column=0
        )


        self.reflectivity_slider = tk.Scale(
            self.frame,
            from_=50,
            to=100,
            orient=tk.HORIZONTAL,
            command=self.update_reflectivity
        )

        self.reflectivity_slider.set(
            experiment.mirror.efficiency * 100
        )

        self.reflectivity_slider.grid(
            row=4,
            column=1
        )


        self.reflectivity_value = tk.Label(
            self.frame,
            text=f"{experiment.mirror.efficiency * 100:.0f}%"
        )

        self.reflectivity_value.grid(
            row=4,
            column=2
        )


    def update_power(self, value):

        self.experiment.light.power = float(value)

        self.power_value.config(
            text=f"{float(value):.0f}"
        )

        self.refresh()



    def update_angle(self, value):

        self.experiment.light.angle = float(value)

        self.angle_value.config(
            text=f"{float(value):.0f}°"
        )

        self.refresh()



    def update_mirror_angle(self, value):

        angle = float(value)

        self.mirror_value.config(
            text=f"{angle:.0f}°"
        )

        self.angle_callback(
            angle
        )



    def update_step(self, value):

        self.experiment.mirror.step = int(value)

        self.step_value.config(
            text=f"{int(value)}"
        )

        print(
            "Mirror step changed:",
            self.experiment.mirror.step
        )

        self.refresh()

    def update_reflectivity(self, value):

        pct = float(value)

        self.experiment.mirror.efficiency = pct / 100.0

        self.reflectivity_value.config(
            text=f"{pct:.0f}%"
        )

        self.refresh()



    def refresh(self):

        self.update_callback()