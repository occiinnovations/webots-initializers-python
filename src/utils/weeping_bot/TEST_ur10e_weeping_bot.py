from controller import Robot
import main as mpy
import cv_logic as cvl
import threading

my_robot = Robot()
timestep = int(my_robot.getBasicTimeStep())


ARM = {

    1: [my_robot.getDevice("shoulder_pan_joint"), my_robot.getDevice("shoulder_pan_joint_sensor")],
    2: [my_robot.getDevice("elbow_joint"), my_robot.getDevice("elbow_joint_sensor")],
    3: [my_robot.getDevice("shoulder_lift_joint"), my_robot.getDevice("shoulder_lift_joint_sensor")],
    4: [my_robot.getDevice("wrist_1_joint"), my_robot.getDevice("wrist_1_joint_sensor")],
    5: [my_robot.getDevice("wrist_2_joint"), my_robot.getDevice("wrist_2_joint_sensor")],
    6: [my_robot.getDevice("wrist_3_joint"), my_robot.getDevice("wrist_3_joint_sensor")]

}

for a_link in ARM.values():
    try:
        a_link[1].enable(timestep)
    except:
        print(f"Couldn't process {a_link[1]}")
print("Arm Done")

threading.Thread(target=cvl.start_camera, daemon=True).start()
mpy.activate_weep(ARM)
print("cam on?")


# Important
while my_robot.step(timestep) != -1:
    print("Sim Active")
    pass
