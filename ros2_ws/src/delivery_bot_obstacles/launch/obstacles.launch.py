from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time", default="true")

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "use_sim_time", default_value="true", description="Use simulation clock"
            ),
            Node(
                package="delivery_bot_obstacles",
                executable="lidar_filter",
                name="lidar_filter",
                output="screen",
                parameters=[{"use_sim_time": use_sim_time}],
            ),
            Node(
                package="delivery_bot_obstacles",
                executable="dynamic_obstacle_monitor",
                name="dynamic_obstacle_monitor",
                output="screen",
                parameters=[{"use_sim_time": use_sim_time}],
            ),
        ]
    )

