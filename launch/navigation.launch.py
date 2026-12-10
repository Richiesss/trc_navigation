"""走行計画・追従：経路計画（+ 自律ミッション）と安全停止を起動する。

  ros2 launch trc_navigation navigation.launch.py mission:=~/trc2027/missions/day1.yaml
  ros2 launch trc_navigation navigation.launch.py waypoints:="10,0; 10,5"

外とのやりとりは I/F 表（docs/interface.md）のトピックだけ:
  受け取る  /localization/odometry/global・/localization/odometry/local、/perception/obstacles/*・/perception/terrain/*、/perception/aruco/detections、/localization/gnss/quality、
            /wheel/estop、/cmd_vel（実際に出た指令）
  出す      /cmd_vel_auto（駆動指令の選択へ）、/navigation/planner/*、/navigation/mission/status、/navigation/safety/active
経路計画 → /navigation/cmd_vel_nav（この機能の中だけ）→ 安全停止 → /cmd_vel_auto（ハード担当の設計資料 ros2-topics.md のとおり）。
safety:=false のときは、経路計画が /cmd_vel_auto に直接出す（試験用）。
障害物検出と一緒に起動するときは trc_bringup の navigation.launch.py を使う。
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, PythonExpression
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    mission = LaunchConfiguration('mission')
    safety = LaunchConfiguration('safety')
    planner_out = PythonExpression(["'/navigation/cmd_vel_nav' if '", safety, "'.lower() == 'true' else '/cmd_vel_auto'"])
    return LaunchDescription([
        DeclareLaunchArgument('mission', default_value='',
                              description='ミッションファイル（緯度・経度のチェックポイント）。指定すると waypoints は使わない'),
        DeclareLaunchArgument('waypoints', default_value='',
                              description='map 座標のウェイポイント "x,y; x,y"（mission を使わないとき）'),
        DeclareLaunchArgument('max_speed', default_value='0.5', description='最高速度 [m/s]'),
        DeclareLaunchArgument('safety', default_value='true',
                              description='true で安全停止を通す（前方に障害物があれば前進を止める）'),
        Node(
            package='trc_navigation', executable='local_planner_node', name='local_planner',
            parameters=[{
                'waypoints': ParameterValue(PythonExpression(
                    ["'' if '", mission, "' else '", LaunchConfiguration('waypoints'), "'"]), value_type=str),
                'max_speed': ParameterValue(LaunchConfiguration('max_speed'), value_type=float),
            }],
            remappings=[('cmd_vel', planner_out)],
        ),
        Node(
            package='trc_navigation', executable='mission_node', name='mission',
            parameters=[{'mission_file': mission}],
            condition=IfCondition(PythonExpression(["'", mission, "' != ''"])),
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([FindPackageShare('trc_navigation'), 'launch', 'safety.launch.py']),
            condition=IfCondition(safety),
        ),
    ])
