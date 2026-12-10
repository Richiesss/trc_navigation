"""安全停止（safety_stop_node）だけを起動する。

  ros2 launch trc_navigation safety.launch.py

/navigation/cmd_vel_nav（経路計画の指令）を、/perception/obstacles/stop（周辺認識）に応じて止めてから /cmd_vel_auto（駆動指令の選択へ）に出す。
ふつうは navigation.launch.py が一緒に起動する。シミュレーターで経路計画を使わずに走らせる（決まった道筋）ときに単独で使う。
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('cmd_in', default_value='/navigation/cmd_vel_nav', description='止める前の速度指令'),
        DeclareLaunchArgument('cmd_out', default_value='/cmd_vel_auto',
                              description='自律走行の速度指令（駆動指令の選択 cmd_selector へ）'),
        Node(
            package='trc_navigation', executable='safety_stop_node', name='safety_stop',
            remappings=[('cmd_vel_in', LaunchConfiguration('cmd_in')),
                        ('cmd_vel_out', LaunchConfiguration('cmd_out'))],
        ),
    ])
