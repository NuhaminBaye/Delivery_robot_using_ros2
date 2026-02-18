# Smart Delivery Robot (ROS2 Humble + Gazebo)

This repository contains a full ROS2 Humble simulation project for a smart delivery robot targeting urban markets. It includes a differential-drive robot model, Gazebo world, Nav2 configuration, obstacle handling nodes, and a delivery scheduler with multi-goal missions.

## Workspace layout

```
ros2_ws/
  src/
    delivery_bot_description/   # URDF/Xacro and robot description
    delivery_bot_world/         # Gazebo world and spawn launch
    delivery_bot_nav/           # Nav2 + SLAM/map configs and RViz
    delivery_bot_obstacles/     # LiDAR filter and obstacle monitoring
    delivery_bot_delivery/      # Delivery scheduler and goal sender
```

## Quickstart (Ubuntu 22.04, ROS2 Humble)

```bash
# 1) Install ROS2 Humble desktop-full and Gazebo (classic) if not present
# 2) Get dependencies
sudo apt update
sudo apt install -y python3-colcon-common-extensions ros-humble-gazebo-ros-pkgs ros-humble-nav2-bringup ros-humble-slam-toolbox ros-humble-xacro

# 3) Build
cd ros2_ws
colcon build --symlink-install
source install/setup.bash

# 4) Launch Gazebo with robot in urban world
ros2 launch delivery_bot_world world.launch.py

# 5) Launch Nav2 stack
ros2 launch delivery_bot_nav nav2.launch.py

# 6) Start delivery mission (multi-goal)
ros2 run delivery_bot_delivery delivery_scheduler.py
```

## Testing checklist
- Robot model: `ros2 launch delivery_bot_description display.launch.py` and verify TF tree + geometry.
- Gazebo world spawn: `ros2 launch delivery_bot_world world.launch.py` and check robot spawns at origin.
- Nav2 bringup: `ros2 launch delivery_bot_nav nav2.launch.py` then set 2D Pose/Goal in RViz (config at `delivery_bot_nav/rviz/nav2_default_view.rviz`).
- Obstacle nodes: `ros2 launch delivery_bot_obstacles obstacles.launch.py` and echo `/obstacle_alert`.
- Delivery scheduler: `ros2 launch delivery_bot_delivery delivery.launch.py` to dispatch all goals from `config/delivery_points.yaml`.

## Common fixes
- Nothing moves: ensure `/cmd_vel` is driven by Nav2 (check `ros2 topic echo /odom` for updates).
- Map not found: verify `map.pgm` is installed and `map` arg in `nav2.launch.py`.
- TF issues: confirm `robot_state_publisher` is running (in `delivery_bot_description` launch).
- Gazebo plugins missing: install `ros-humble-gazebo-ros-pkgs`.

## Final one-liners
- Launch Gazebo: `ros2 launch delivery_bot_world world.launch.py`
- Launch Nav2: `ros2 launch delivery_bot_nav nav2.launch.py`
- Start delivery missions: `ros2 launch delivery_bot_delivery delivery.launch.py`

## Report-ready summary
Built a differential-drive delivery robot with LiDAR, Nav2-based navigation on a provided static map, obstacle monitoring, and a multi-goal delivery scheduler. A custom urban Gazebo world (roads, sidewalks, static and moving obstacles) validates routing and avoidance. Launch files are single-command to bring up Gazebo, Nav2, and missions; configs are in package `config/` folders with RViz support for visualization. Contributor mapping matches the requested roles.

## Contributors mapping
- Nuhamin Baye — Nav2 navigation & path planning
- Nuhamin Emnebered — Obstacle detection & avoidance
- Feven Hailu — Delivery scheduling system
- Blen Gebre — Gazebo urban environment design

See each package README or launch/config files for details. All code is ready-to-run and uses `use_sim_time` for Gazebo.

