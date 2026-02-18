import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Quaternion
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from tf_transformations import quaternion_from_euler


class GoalSender(Node):
    def __init__(self):
        super().__init__("goal_sender")
        self.declare_parameter("frame_id", "map")
        self.declare_parameter("goal_topic", "goal_pose")
        self.declare_parameter("pose", [0.5, 0.0, 0.0])
        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self.timer = self.create_timer(1.0, self._maybe_send)
        self.sent = False

    def _maybe_send(self):
        if self.sent or not self.client.wait_for_server(timeout_sec=0.1):
            return
        pose = self.get_parameter("pose").value
        msg = NavigateToPose.Goal()
        msg.pose = self._pose_msg(pose[0], pose[1], pose[2])
        self.get_logger().info(f"Sending goal {pose}")
        self.client.send_goal_async(msg)
        self.sent = True

    def _pose_msg(self, x, y, yaw):
        q = quaternion_from_euler(0, 0, yaw)
        pose = PoseStamped()
        pose.header.frame_id = self.get_parameter("frame_id").value
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = float(x)
        pose.pose.position.y = float(y)
        pose.pose.orientation = Quaternion(
            x=float(q[0]), y=float(q[1]), z=float(q[2]), w=float(q[3])
        )
        return pose


def main(args=None):
    rclpy.init(args=args)
    node = GoalSender()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()

