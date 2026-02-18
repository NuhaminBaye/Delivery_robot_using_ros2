import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_share = get_package_share_directory("delivery_bot_nav")
    params_file = LaunchConfiguration(
        "params_file", default=os.path.join(pkg_share, "config", "nav2_params.yaml")
    )
    use_sim_time = LaunchConfiguration("use_sim_time", default="true")
    map_yaml = LaunchConfiguration(
        "map", default=os.path.join(pkg_share, "maps", "map.yaml")
    )

    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
          os.path.join(get_package_share_directory("nav2_bringup"), "launch", "bringup_launch.py")
        ),
        launch_arguments={
            "use_sim_time": use_sim_time,
            "slam": "False",
            "map": map_yaml,
            "params_file": params_file,
        }.items(),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "use_sim_time", default_value="true", description="Use simulation clock"
            ),
            DeclareLaunchArgument(
                "map", default_value=os.path.join(pkg_share, "maps", "map.yaml")
            ),
            DeclareLaunchArgument(
                "params_file",
                default_value=os.path.join(pkg_share, "config", "nav2_params.yaml"),
            ),
            nav2_launch,
        ]
    )

