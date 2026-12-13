import math
from controller import Robot

# Initialization
my_robot = Robot()
timestep = int(my_robot.getBasicTimeStep())

# Motor/Wheel Storage & Sensors
WHEELS = {

    1: [my_robot.getDevice("wheel1"), my_robot.getDevice("wheel1sensor")],
    2: [my_robot.getDevice("wheel2"), my_robot.getDevice("wheel2sensor")],
    3: [my_robot.getDevice("wheel3"), my_robot.getDevice("wheel3sensor")],
    4: [my_robot.getDevice("wheel4"), my_robot.getDevice("wheel4sensor")]

}

ARM = {

    1: [my_robot.getDevice("arm1"), my_robot.getDevice("arm1sensor")],
    2: [my_robot.getDevice("arm2"), my_robot.getDevice("arm2sensor")],
    3: [my_robot.getDevice("arm3"), my_robot.getDevice("arm3sensor")],
    4: [my_robot.getDevice("arm4"), my_robot.getDevice("arm4sensor")],
    5: [my_robot.getDevice("arm5"), my_robot.getDevice("arm5sensor")],

}

# Wheel Sensor Activation
for a_wheel in WHEELS.values():
    try:
        a_wheel[1].enable(timestep)
    except:
        print(f"Couldn't process {a_wheel[1]}")
print("Wheels Done")

# Motor Sensor Activation
for a_link in ARM.values():
    try:
        a_link[1].enable(timestep)
    except:
        print(f"Couldn't process {a_link[1]}")
print("Arm Done")

# Simulation Loop
while my_robot.step(timestep) != -1:
    # Type Here, note it is a while loop
    print(f"____sim_active____")
    pass
