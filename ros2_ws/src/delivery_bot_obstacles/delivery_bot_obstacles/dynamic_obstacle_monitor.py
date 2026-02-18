import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Bool


class DynamicObstacleMonitor(Node):
    """
    Very lightweight detector: flags if any LiDAR reading is closer than a threshold.
    Downstream nodes can subscribe to /obstacle_alert to trigger slow/stop behaviors.
    """

    def __init__(self):
        super().__init__("dynamic_obstacle_monitor")
        self.declare_parameter("scan_topic", "filtered_scan")
        self.declare_parameter("alert_topic", "obstacle_alert")
        self.declare_parameter("alert_range", 0.6)
        scan_topic = self.get_parameter("scan_topic").value
        self.alert_range = float(self.get_parameter("alert_range").value)
        self.pub = self.create_publisher(Bool, self.get_parameter("alert_topic").value, 10)
        self.sub = self.create_subscription(LaserScan, scan_topic, self.on_scan, 10)
        self.get_logger().info(
            f"Monitoring {scan_topic}; publishing alerts when obstacles < {self.alert_range} m"
        )

    def on_scan(self, msg: LaserScan):
        too_close = any(r < self.alert_range for r in msg.ranges if r > 0.0)
        alert = Bool()
        alert.data = bool(too_close)
        self.pub.publish(alert)


def main(args=None):
    rclpy.init(args=args)
    node = DynamicObstacleMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()

