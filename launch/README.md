# Launch Configuration

This directory contains the ROS 2 launch configuration for the TurtleBot3 autonomous navigation system.

### bringup.launch.py

Integrates the following components:

- **Gazebo:** Starts the TurtleBot3 simulation environment.
- **Nav2:** Initializes the navigation stack with the configured map.
- **RViz2:** Provides visualization of the robot and navigation environment.

All three components are launched together to support simulated waypoint-based autonomous navigation.
