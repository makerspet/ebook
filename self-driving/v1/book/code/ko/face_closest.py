"""25 cm 안에서 가장 가까운 물체를 향해 제자리에서 회전해요.

로봇 소프트웨어의 컨테이너 안에서 실행하세요:  python3 face_closest.py
Ctrl+C로 멈춰요.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # 미터: 이보다 먼 것은 무시
TURN_SPEED = 1.0     # 초당 라디안, 최대값
ON_TARGET = math.radians(5)  # 이 정도면 충분히 가까움: 회전 멈춤


def robot_angle(scan, i):
    """로봇이 보는 스캔 점 i의 각도: 0 = 정면, + = 왼쪽, - = 오른쪽.

    로봇의 LiDAR는 거꾸로 장착돼 있어서 각도가 반대 방향으로 돌고,
    뒤쪽에서 시작해요. 180도에서 스캔 각도를 빼면 둘 다 바로잡혀요.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180도 범위로 맞춤


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # MAX_DISTANCE 안에서 가장 가까운 유효한 점을 찾아요.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'가장 가까운 물체: {closest:.2f} m, 각도 {math.degrees(angle):4.0f}도')
            if abs(angle) > ON_TARGET:
                # 물체 쪽으로 회전해요. 각도가 양수면 왼쪽, 음수면 오른쪽이에요.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # 빈 Twist는 “정지”라는 뜻


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C는 직접 처리
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 종료하기 전에 바퀴를 멈춤
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
