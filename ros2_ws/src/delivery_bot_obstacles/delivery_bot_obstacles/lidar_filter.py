import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class LidarFilter(Node):
    def __init__(self):
        super().__init__("lidar_filter")
        self.declare_parameter("min_range", 0.15)
        self.declare_parameter("max_range", 10.0)
        self.declare_parameter("input_topic", "scan")
        self.declare_parameter("output_topic", "filtered_scan")

        input_topic = self.get_parameter("input_topic").value
        output_topic = self.get_parameter("output_topic").value

        self.sub = self.create_subscription(LaserScan, input_topic, self.on_scan, 10)
        self.pub = self.create_publisher(LaserScan, output_topic, 10)
        self.get_logger().info(
            f"Filtering LiDAR from {input_topic} -> {output_topic}"
        )

    def on_scan(self, msg: LaserScan):
        min_r = float(self.get_parameter("min_range").value)
        max_r = float(self.get_parameter("max_range").value)
        filtered = LaserScan()
        filtered.header = msg.header
        filtered.angle_min = msg.angle_min
        filtered.angle_max = msg.angle_max
        filtered.angle_increment = msg.angle_increment
        filtered.time_increment = msg.time_increment
        filtered.scan_time = msg.scan_time
        filtered.range_min = min_r
        filtered.range_max = max_r
        filtered.ranges = []
        filtered.intensities = []

        for r, i in zip(msg.ranges, msg.intensities or [0.0] * len(msg.ranges)):
            if r < min_r or r > max_r:
                filtered.ranges.append(float("inf"))
                filtered.intensities.append(0.0)
            else:
                filtered.ranges.append(r)
                filtered.intensities.append(i)

        self.pub.publish(filtered)


def main(args=None):
    rclpy.init(args=args)
    node = LidarFilter()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()

