import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'surface_perception'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Use one clean glob for all launch files
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        # Include your world files
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*.world')),
        # Include your URDF/Xacro files
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.xacro')),
        # Include your heightmap textures
        (os.path.join('share', package_name, 'media/textures'), glob('media/textures/*.png')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='salman',
    maintainer_email='msalman.mts44ceme@student.nust.edu.pk',
    description='Surface differentiation using sensor fusion',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'friction_estimator = surface_perception.friction_estimator:main',
        ],
    },
)