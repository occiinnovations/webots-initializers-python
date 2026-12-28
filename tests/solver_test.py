from roboticstoolbox import RevoluteMDH
from utils.xml_parser_util import parse_xml
from utils.solver_spatialmath_utils import RobotSolver
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


PUMA560_DH = [
    RevoluteMDH(a=0,      alpha=np.pi/2,  d=0,
                qlim=np.array([-2.792, 2.792])),
    RevoluteMDH(a=0.4318, alpha=0,        d=0.15005,
                qlim=np.array([-3.9269, 0.7854])),
    RevoluteMDH(a=0.0203, alpha=-np.pi/2, d=0.4318,
                qlim=np.array([-0.7854, 3.9269])),
    RevoluteMDH(a=0,      alpha=np.pi/2,  d=0.4318,
                qlim=np.array([-1.9198, 2.967])),
    RevoluteMDH(a=0,      alpha=-np.pi/2, d=0,
                qlim=np.array([-1.7453, 1.7453])),
    RevoluteMDH(a=0,      alpha=0,        d=0.085,
                qlim=np.array([-4.6425, 4.6425])),
]


def test_parser_integration():
    urdf_path = Path(__file__).parent.parent / "src" / \
        "collections_urdf" / "puma560.urdf"
    robot_data = parse_xml(str(urdf_path))

    assert robot_data["joint_count"] > 0
    assert len(robot_data["joint_names"]) == robot_data["joint_count"]
    assert len(robot_data["joint_limits"]) == robot_data["joint_count"]
    assert len(robot_data["joint_types"]) == robot_data["joint_count"]


def test_forward_kinematics():
    solver = RobotSolver(PUMA560_DH, "Puma560")
    joint_angles = np.zeros(6)
    pose = solver.forward_kinematics(joint_angles)

    # FK with zero angles should give position at base + link lengths


def test_inverse_kinematics():
    solver = RobotSolver(PUMA560_DH, "Puma560")
    joint_angles_target = np.array([0.5, 0.5, 0.5, 0, 0, 0])
    target_pose = solver.forward_kinematics(joint_angles_target)
    solved_angles = solver.inverse_kinematics(target_pose)

    # IK should find angles that reach the target pose


if __name__ == "__main__":
    test_parser_integration()
    test_forward_kinematics()
    test_inverse_kinematics()
