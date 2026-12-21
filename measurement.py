import math


class Measurement:

    def __init__(self):

        self.hit = False

        self.received_energy = 0

        self.distance_efficiency = 1.0

        self.beam_diameter = 0


    def evaluate(self, experiment):

        target = experiment.target

        light = experiment.light

        mirror = experiment.mirror


        angle = math.radians(
            experiment.beam_angle
        )


        self.hit = False

        self.received_energy = 0


        start_x = 350
        start_y = 190


        for distance in range(0, 400, 5):

            x = (
                start_x +
                math.cos(angle) * distance
            )

            y = (
                start_y -
                math.sin(angle) * distance
            )


            if (
                target.x <= x <= target.x + target.width
                and
                target.y <= y <= target.y + target.height
            ):

                self.hit = True

                target.hit = True


                # Simple distance loss model

                self.distance_efficiency = (
                    1 - (distance / 1000)
                )


                if self.distance_efficiency < 0:

                    self.distance_efficiency = 0


                # Beam spread model
                #
                # divergence creates a larger beam
                # as distance increases

                self.beam_diameter = (
                    distance *
                    light.divergence
                )


                if self.beam_diameter < 1:

                    self.beam_diameter = 1


                beam_area = (
                    math.pi *
                    (self.beam_diameter / 2) ** 2
                )


                target_area = (
                    target.width *
                    target.height
                )


                capture_efficiency = (
                    target_area /
                    beam_area
                )


                if capture_efficiency > 1:

                    capture_efficiency = 1


                self.received_energy = (
                    light.power
                    *
                    mirror.efficiency
                    *
                    self.distance_efficiency
                    *
                    capture_efficiency
                )


                return True


        target.hit = False

        return False