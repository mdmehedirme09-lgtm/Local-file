from pyniryo import *

# -------------------------
# Constants
# -------------------------

workspace_name = "workspace_1"
robot_ip_address = "169.254.200.200"

# Camera observation pose
observation_pose = PoseObject(
    x=0.16,
    y=0.0,
    z=0.35,
    roll=0.0,
    pitch=1.57,
    yaw=0.0
)

# Place pose
place_pose = PoseObject(
    x=0.0,
    y=-0.2,
    z=0.12,
    roll=0.0,
    pitch=1.57,
    yaw=-1.57
)

# -------------------------
# Connect to robot
# -------------------------

robot = NiryoRobot(robot_ip_address)

robot.calibrate_auto()
robot.update_tool()

# Move camera above workspace
robot.move_pose(observation_pose)

# -------------------------
# Detect object
# -------------------------

obj_found, obj_pose, shape, color = robot.get_target_pose_from_cam(
    workspace_name,
    height_offset=0.0,
    shape=ObjectShape.ANY,
    color=ObjectColor.ANY
)

# -------------------------
# Process result
# -------------------------

if obj_found:

    print("Object found!")
    print("Shape :", shape)
    print("Color :", color)
    print("Pose  :", obj_pose)

    # Pick object
    robot.pick_from_pose(obj_pose)

    # Place object
    robot.place_from_pose(place_pose)

else:
    print("No object found")

# -------------------------
# End program
# -------------------------

robot.set_learning_mode(True)
robot.close_connection()