from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    map_yaml = LaunchConfiguration('map')

    map_arg = DeclareLaunchArgument(
        'map',
        default_value='/home/sakshiingale/maps/tb3_world_map.yaml',
        description='Full path to map yaml file'
    )

    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('turtlebot3_gazebo'),
                'launch',
                'turtlebot3_world.launch.py'
            )
        )
    )

    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('nav2_bringup'),
                'launch',
                'bringup_launch.py'
            )
        ),
        launch_arguments={
            'map': map_yaml,
            'use_sim_time': 'True',
            'params_file': '/opt/ros/humble/share/nav2_bringup/params/nav2_params.yaml'
        }.items()
    )

    rviz_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('nav2_bringup'),
                'launch',
                'rviz_launch.py'
            )
        ),
        launch_arguments={
            'use_sim_time': 'True'
        }.items()
    )

    return LaunchDescription([
        map_arg,
        gazebo_launch,
        nav2_launch,
        rviz_launch,
    ])
