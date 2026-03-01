import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
import xacro

def generate_launch_description():
    package_name = 'surface_perception'
    pkg_share = get_package_share_directory(package_name)

    # 1. SET FILENAMES (Ensure this matches your 'ls' output)
    world_file_name = 'surface_test.world'
    world_path = os.path.join(pkg_share, 'worlds', world_file_name)
    xacro_file = os.path.join(pkg_share, 'urdf', 'robot.urdf.xacro')

    # 2. PROCESS URDF
    robot_description_config = xacro.process_file(xacro_file)
    robot_desc = robot_description_config.toxml()

    # 3. SET GAZEBO MODEL PATH (Crucial for heightmaps)
    # This tells Gazebo that 'model://surface_perception' refers to your install folder
    gazebo_model_path = os.path.join(pkg_share, '..')
    os.environ["GAZEBO_MODEL_PATH"] = gazebo_model_path

    # 4. GAZEBO NODES
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')]),
        launch_arguments={'world': world_path, 'verbose': 'true'}.items()
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_desc, 'use_sim_time': True}]
    )

    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'surface_bot', '-z', '0.1'],
        output='screen'
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher,
        spawn_entity
    ])