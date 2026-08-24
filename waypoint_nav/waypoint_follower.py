#!/usr/bin/env python3
import rclpy
from rclpy.duration import Duration
from nav2_simple_commander.robot_navigator import BasicNavigator
from geometry_msgs.msg import PoseStamped

def create_pose(navigator, x, y, yaw=0.0):
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = x
    pose.pose.position.y = y
    pose.pose.orientation.w = 1.0  # facing default direction; refine later if needed
    return pose

def main():
    rclpy.init()
    navigator = BasicNavigator()

    # Set initial pose (must match where the robot actually spawned in Gazebo)
    initial_pose = create_pose(navigator, 0.0, 0.0)
    navigator.setInitialPose(initial_pose)

    # Wait for Nav2 to fully activate
    navigator.waitUntilNav2Active()

    # Waypoints captured from RViz "Publish Point" clicks
    waypoints = [
        create_pose(navigator, 2.4670677185058594, 0.799660861492157),
        create_pose(navigator, 2.0674405097961426, -1.750352382659912),
        create_pose(navigator, 0.31922316551208496, -0.6331558227539062),
    ]

    navigator.followWaypoints(waypoints)

    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback:
            print(f'Executing waypoint {feedback.current_waypoint + 1}/{len(waypoints)}')

    result = navigator.getResult()
    print(f'Navigation result: {result}')

    rclpy.shutdown()

if __name__ == '__main__':
    main()
