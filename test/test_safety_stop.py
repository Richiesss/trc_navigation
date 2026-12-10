"""安全停止（走行計画・追従の出口）：前方に障害物があるときは前進だけを止める。"""

from trc_navigation.safety_stop_node import filter_command


def test_safety_filter():
    assert filter_command(0.5, 0.1, blocked=True) == (0.0, 0.1, True)     # 前進は止め、回転は通す
    assert filter_command(-0.3, 0.0, blocked=True) == (-0.3, 0.0, False)  # 後退は通す
    assert filter_command(0.5, 0.1, blocked=False) == (0.5, 0.1, False)
