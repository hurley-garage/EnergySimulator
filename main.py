print("ALL MAIN IMPORTS STARTED")

print("before light_source")
from light_source import LightSource
print("after light_source")
print("before mirror")
from mirror import Mirror
print("after mirror")
print("before target")
from target import Target
print("after target")
print("before experiment")
from experiment import Experiment
print("after experiment")
print("before reflection_interaction")
from reflection_interaction import ReflectionInteraction
print("after reflection_interaction")
print("before measurement")
from measurement import Measurement
print("after measurement")
print("before visualization_main")
from visualization_main import Visualization
print("after visualization_main")

print("ALL MAIN IMPORTS COMPLETE")

print("===================================")
print(" Energy Management Simulator v0.1")
print("===================================")
print()


# Create objects

light = LightSource(
    "Demo Light",
    100,
    0,
    0,
    0
)


mirror = Mirror(
    "Primary Mirror",
    0,
    50,
    25,
    5
)


target = Target(
    "Primary Target",
    650,
    50
)


# Create experiment

experiment = Experiment(
    light,
    mirror,
    target
)


# Create interaction

reflection = ReflectionInteraction()

experiment.reflection = reflection


# Initialize visual beam state only
# Does not run experiment or create history

experiment.beam_angle = reflection.execute(
    experiment
)


# Create measurement

experiment.measurement = Measurement()


# Start visualization

visual = Visualization(
    experiment
)

visual.show()