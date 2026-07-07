from setuptools import find_packages, setup

package_name = 'system_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vadivelan',
    maintainer_email='vadivelan@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'cpu_talker = system_monitor.cpu_monitor_node:main',
            'ram_talker = system_monitor.ram_monitor_node:main',
            'temp_talker = system_monitor.temp_monitor_node:main',
            'mon_listener = system_monitor.disp_moni_use_node:main',
        ],
    },
)
