from setuptools import setup

package_name = "delivery_bot_obstacles"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
        (f"share/{package_name}/launch", ["launch/obstacles.launch.py"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Delivery Robot Team",
    maintainer_email="team@example.com",
    description="LiDAR-based obstacle detection nodes.",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "lidar_filter = delivery_bot_obstacles.lidar_filter:main",
            "dynamic_obstacle_monitor = delivery_bot_obstacles.dynamic_obstacle_monitor:main",
        ]
    },
)

