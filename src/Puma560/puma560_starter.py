from controller import Robot

my_robot = Robot()
timestep = int(my_robot.getBasicTimeStep())

ARM = {
    1: [my_robot.getDevice("joint1"), my_robot.getDevice("sens1")],
    2: [my_robot.getDevice("joint2"), my_robot.getDevice("sens2")],
    3: [my_robot.getDevice("joint3"), my_robot.getDevice("sens3")],
    4: [my_robot.getDevice("joint4"), my_robot.getDevice("sens4")],
    5: [my_robot.getDevice("joint5"), my_robot.getDevice("sens5")],
    6: [my_robot.getDevice("joint6"), my_robot.getDevice("sens6")]
}

for a_link in ARM.values():
    try:
        a_link[1].enable(timestep)
    except:
        print(f"Couldn't process {a_link[1]}")
print("Arm Done")

# Simulation Loop
while my_robot.step(timestep) != -1:
    # Place Code Here:
    pass
