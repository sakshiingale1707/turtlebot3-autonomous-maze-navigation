# TurtleBot3 Autonomous Maze Navigation

A ROS 2-based mobile robot navigation project using TurtleBot3, Gazebo, Nav2 and RViz2. The project demonstrates simulated robot navigation through a mapped environment using predefined waypoints and Nav2's waypoint-following capabilities.

## 🎥 Project Demo

![TurtleBot3 Autonomous Maze Navigation](media/maze_navigation_demo.gif)

[▶ Watch the complete demonstration](media/maze_navigation_demo.webm)

## 🚀 Project Overview

This project implements waypoint-based autonomous navigation for a TurtleBot3 robot in a simulated maze environment.

The robot uses a predefined map and the ROS 2 Navigation2 (Nav2) stack to navigate through a sequence of target positions.

The navigation process is controlled using Python and Nav2 Simple Commander.

## 🛠 Technologies Used

- ROS 2 Humble
- Python 3
- TurtleBot3
- Gazebo
- RViz2
- Navigation2 (Nav2)
- Nav2 Simple Commander
- Linux Ubuntu 22.04

## ⚙️ System Architecture

**Simulation and Navigation Flow**

1. Gazebo launches the TurtleBot3 simulation.
2. Nav2 starts with the provided map and navigation parameters.
3. RViz2 provides visualisation of the robot and navigation environment.
4. The waypoint follower initializes the robot's estimated starting pose.
5. Predefined waypoint coordinates are passed to Nav2.
6. Nav2 plans and executes navigation toward successive waypoints.
7. Feedback reports the current waypoint being executed.

## 📁 Project Structure

```text
turtlebot3-autonomous-maze-navigation/
│
├── launch/
│   └── bringup.launch.py
│
├── media/
│   ├── maze_navigation_demo.gif
│   └── maze_navigation_demo.webm
│
├── resource/
│   └── waypoint_nav
│
├── test/
│
├── waypoint_nav/
│   ├── __init__.py
│   └── waypoint_follower.py
│
├── package.xml
├── setup.cfg
├── setup.py
└── README.md
```

## 🔧 Installation and Setup

### 1. Prerequisites

Install and configure:

- Ubuntu 22.04
- ROS 2 Humble
- TurtleBot3 simulation packages
- Nav2
- Nav2 Simple Commander

### 2. Clone the repository

```bash
cd ~/ros2_ws/src

git clone https://github.com/sakshiingale1707/turtlebot3-autonomous-maze-navigation.git
```

### 3. Build the package

```bash
cd ~/ros2_ws

source /opt/ros/humble/setup.bash

colcon build --packages-select waypoint_nav

source install/setup.bash
```

### 4. Configure TurtleBot3

Set the TurtleBot3 model environment variable to match your simulated robot.

```bash
export TURTLEBOT3_MODEL=burger
```

### 5. Launch the simulation and navigation

```bash
ros2 launch waypoint_nav bringup.launch.py
```

The launch file starts Gazebo, Nav2 and RViz2.

Make sure the map path configured in the launch file points to your map YAML file.

### 6. Execute waypoint navigation

In a new terminal:

```bash
source /opt/ros/humble/setup.bash

source ~/ros2_ws/install/setup.bash

ros2 run waypoint_nav waypoint_follower
```

The robot will execute the predefined waypoint sequence using Nav2.

## 🧠 Key Learning Areas

- ROS 2 package development
- Mobile robot simulation
- Navigation2 integration
- Map-based navigation
- Waypoint-based motion execution
- Python-based robot navigation control
- Gazebo and RViz2 integration

## 🔮 Future Improvements

- Dynamic waypoint generation
- Improved orientation handling
- More robust initial-pose estimation
- Obstacle-aware waypoint selection
- Autonomous exploration and navigation improvements

## 👩‍💻 Author

**Sakshi Prabhakar Ingale**

B.Tech – Robotics and Automation

GitHub: [@sakshiingale1707](https://github.com/sakshiingale1707)
