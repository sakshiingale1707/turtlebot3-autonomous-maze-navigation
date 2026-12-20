# Waypoint Navigation

This directory contains the Python implementation of TurtleBot3 waypoint-based autonomous navigation using ROS 2 and Nav2.

### waypoint_follower.py

The waypoint follower:

- Initializes the Nav2 navigation interface.
- Sets the robot's initial estimated pose.
- Defines a sequence of predefined navigation waypoints.
- Sends waypoint goals to Nav2.
- Monitors navigation feedback and execution results.

The implementation uses Nav2 Simple Commander to manage waypoint navigation.

### __init__.py

Initializes the Python package.

