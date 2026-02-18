from setuptools import setup

package_name = "delivery_bot_delivery"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
        (f"share/{package_name}/config", ["config/delivery_points.yaml"]),
        (f"share/{package_name}/launch", ["launch/delivery.launch.py"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Delivery Robot Team",
    maintainer_email="team@example.com",
    description="Multi-goal delivery scheduler for Nav2.",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "delivery_scheduler = delivery_bot_delivery.delivery_scheduler:main",
            "goal_sender = delivery_bot_delivery.goal_sender:main",
        ]
    },
)

