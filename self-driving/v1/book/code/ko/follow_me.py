"""로봇 앞에서 가장 가까운 물체를 40 cm 거리를 두고 따라가요.

로봇 소프트웨어의 컨테이너 안에서 실행하세요:  python3 follow_me.py
Ctrl+C로 멈춰요.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # 미터: 뒤에서 유지할 거리
SEE_DISTANCE = 1.00    # 미터: 이보다 먼 것은 무시
SEE_ANGLE = math.radians(30)  # 정면에서 양쪽으로 30도씩 봄
MAX_SPEED = 0.15       # 초당 미터
MAX_TURN = 1.0         # 초당 라디안


def robot_angle(scan, i):
    """로봇이 보는 스캔 점 i의 각도: 0 = 정면, + = 왼쪽, - = 오른쪽.

    로봇의 LiDAR는 거꾸로 장착돼 있어서 각도가 반대 방향으로 돌고,
    뒤쪽에서 시작해요. 180도에서 스캔 각도를 빼면 둘 다 바로잡혀요.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180도 범위로 맞춤


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # 로봇 앞의 원뿔 범위에서 가장 가까운 점을 찾아요.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'따라가는 중: {closest:.2f} m, 각도 {math.degrees(angle):4.0f}도')
            # 거리를 좁히도록 주행하고(너무 가까우면 후진) 목표 쪽으로 방향을 틀어요.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # 보이는 것이 없으면 정지


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C는 직접 처리
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 종료하기 전에 바퀴를 멈춤
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
