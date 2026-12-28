import numpy as np
from spatialmath import SE3
from roboticstoolbox import DHRobot, RevoluteMDH


class RobotSolver:

    def __init__(self, dh_params, robot_name="Robot"):
        self.robot = DHRobot(dh_params, name=robot_name)
        self.name = robot_name

    def forward_kinematics(self, joint_angles):
        return self.robot.fkine(joint_angles)

    def inverse_kinematics(self, target_pose, q0=None):
        if q0 is None:
            q0 = np.zeros(self.robot.n)
        result = self.robot.ikine_LM(target_pose, q0=q0)
        return result.q

    def get_robot(self):
        return self.robot
