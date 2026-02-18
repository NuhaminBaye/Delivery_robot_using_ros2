from setuptools import setup

package_name = "delivery_bot_world"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
        (f"share/{package_name}/worlds", ["worlds/urban_market.world"]),
        (f"share/{package_name}/launch", ["launch/world.launch.py"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Delivery Robot Team",
    maintainer_email="team@example.com",
    description="Gazebo world and spawn utilities.",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={"console_scripts": []},
)

