import os
import yaml
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Quaternion
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from tf_transformations import quaternion_from_euler
from ament_index_python.packages import get_package_share_directory


class DeliveryScheduler(Node):
    def __init__(self):
        super().__init__("delivery_scheduler")
        self.declare_parameter("points_file", "")
        self.declare_parameter("frame_id", "map")
        self.declare_parameter("loop", False)

        points_file = self._resolve_points_file(self.get_parameter("points_file").value)
        self.points, default_loop = self._load_points(points_file)
        self.loop = bool(self.get_parameter("loop").value or default_loop)

        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self.current_idx = 0
        self.active_goal = None
        self.timer = self.create_timer(1.0, self._process)
        self.get_logger().info(
            f"Loaded {len(self.points)} delivery goals from {points_file}; loop={self.loop}"
        )

    def _resolve_points_file(self, user_path: str):
        if user_path:
            return user_path
        pkg_share = get_package_share_directory("delivery_bot_delivery")
        return os.path.join(pkg_share, "config", "delivery_points.yaml")

    def _load_points(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        pts = data.get("points", [])
        loop = data.get("loop", False)
        return pts, loop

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

    def _process(self):
        if not self.client.wait_for_server(timeout_sec=0.1):
            return
        if self.active_goal:
            status = self.active_goal.get_status()
            if status is not None and status > 1:
                self.get_logger().info(
                    f"Goal {self.current_idx + 1}/{len(self.points)} completed with status {status}"
                )
                self.active_goal = None
                self.current_idx += 1
                if self.current_idx >= len(self.points) and self.loop:
                    self.current_idx = 0
            return

        if self.current_idx >= len(self.points):
            self.get_logger().info("All deliveries finished.")
            return

        x, y, yaw = self.points[self.current_idx]
        goal = NavigateToPose.Goal()
        goal.pose = self._pose_msg(x, y, yaw)
        self.get_logger().info(f"Dispatching goal {self.current_idx + 1}: ({x}, {y}, {yaw})")
        self.active_goal = self.client.send_goal_async(goal)


def main(args=None):
    rclpy.init(args=args)
    node = DeliveryScheduler()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()

