import tkinter as tk

from optimizer import Optimizer
from visualization.graph_view import GraphView
from visualization.drawing import Drawing
from visualization.report_view import ReportView
from visualization.history_view import HistoryView
from visualization.controls import Controls
from visualization.light_controls import LightControls

print("ALL VISUALIZATION IMPORTS COMPLETE")

class Visualization:

    def __init__(self, experiment):

        self.experiment = experiment

        self.current_status = None
        self.optimizing = False

        self.window = tk.Tk()

        self.window.title(
            "Energy Simulator Demo"
        )


        self.light_controls = LightControls(
            self.window,
            self.experiment,
            self.draw,
            self.update_angle
        )


        self.controls = Controls(
            self.window,
            self.experiment,
            self.update_angle,
            self.run_optimization,
            self.run_experiment
        )


        self.canvas = tk.Canvas(
            self.window,
            width=1100,
            height=750,
            background="white"
        )

        self.canvas.pack()


        self.graph_view = GraphView(
            self.canvas,
            self.experiment
        )


        self.drawing = Drawing(
            self.canvas,
            self.experiment
        )


        self.report_view = ReportView(
            self.canvas,
            self.experiment
        )


        self.history_view = HistoryView(
            self.canvas,
            self.experiment
        )



    def run_experiment(self):

        if self.experiment.reflection:

            self.experiment.run(
                self.experiment.reflection
            )

        self.draw()



    def run_optimization(self):

        if self.experiment.reflection:

            self.optimizing = True
            self.current_status = None

            optimizer = Optimizer(
                self.experiment
            )

            optimizer.run_scan(
                self.experiment.reflection,
                callback=self.update_scan_display,
                delay=0.3
            )


            self.optimizing = False


            self.light_controls.mirror_slider.set(
                self.experiment.mirror.angle
            )


            self.current_status = None


        self.draw()



    def update_angle(self, value):

        if self.optimizing:

            return


        self.experiment.mirror.angle = float(value)


        self.draw()



    def update_scan_display(self, status):

        self.current_status = status


        if status["complete"]:

            self.light_controls.mirror_slider.set(
                status["best_angle"]
            )

        else:

            self.light_controls.mirror_slider.set(
                status["testing_angle"]
            )


        self.draw()

        self.window.update()



    def draw(self):

        self.canvas.delete("all")

        self.drawing.draw()

        self.report_view.draw(
            self.current_status
        )

        self.history_view.draw()

        self.graph_view.draw()



    def show(self):

        self.draw()

        self.window.mainloop()