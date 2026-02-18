import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    world_pkg = get_package_share_directory("delivery_bot_world")
    desc_pkg = get_package_share_directory("delivery_bot_description")
    world_path = os.path.join(world_pkg, "worlds", "urban_market.world")
    use_sim_time = LaunchConfiguration("use_sim_time", default="true")

    gz = ExecuteProcess(
        cmd=["gazebo", "--verbose", world_path, "-s", "libgazebo_ros_factory.so"],
        output="screen",
    )

    spawn = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory("gazebo_ros"), "launch", "spawn_entity.launch.py"
            )
        ),
        launch_arguments={
            "entity": "delivery_bot",
            "x": "0.0",
            "y": "0.0",
            "z": "0.1",
            "file": os.path.join(desc_pkg, "urdf", "delivery_bot.xacro"),
        }.items(),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "use_sim_time", default_value="true", description="Use simulation clock"
            ),
            gz,
            spawn,
        ]
    )

