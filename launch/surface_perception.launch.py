import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    pkg_share = get_package_share_directory('surface_perception')
    
    # Path to your world file
    world_file_path = os.path.join(pkg_share, 'worlds', 'surface_test.world')
    
    # Path to the Gazebo ROS launch file
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')

    # Start Gazebo server
    start_gazebo_server = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gzserver.launch.py')
        ),
        launch_arguments={'world': world_file_path}.items()
    )

    # Start Gazebo client (the GUI)
    start_gazebo_client = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gzclient.launch.py')
        )
    )

    return LaunchDescription([
        start_gazebo_server,
        start_gazebo_client
    ])
    