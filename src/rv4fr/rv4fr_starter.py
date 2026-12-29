from controller import Robot

my_robot = Robot()
timestep = int(my_robot.getBasicTimeStep())

ARM = {
    1: my_robot.getDevice("rv4fr_joint_1"),
    2: my_robot.getDevice("rv4fr_joint_2"),
    3: my_robot.getDevice("rv4fr_joint_3"),
    4: my_robot.getDevice("rv4fr_joint_4"),
    5: my_robot.getDevice("rv4fr_joint_5"),
    6: my_robot.getDevice("rv4fr_joint_6"),
}
print("Arm Done")

# Simulation Loop
while my_robot.step(timestep) != -1:
    # Place Code Here:
    pass
