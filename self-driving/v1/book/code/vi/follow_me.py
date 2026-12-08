"""Đi theo vật gần nhất phía trước robot, giữ khoảng cách 40 cm.

Chạy bên trong container của phần mềm robot:  python3 follow_me.py
Dừng bằng Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # mét: khoảng cách giữ ở phía sau
SEE_DISTANCE = 1.00    # mét: bỏ qua mọi thứ ở xa hơn
SEE_ANGLE = math.radians(30)  # nhìn 30 độ về mỗi bên so với hướng thẳng phía trước
MAX_SPEED = 0.15       # mét mỗi giây
MAX_TURN = 1.0         # radian mỗi giây


def robot_angle(scan, i):
    """Góc của điểm quét i theo hướng nhìn của robot: 0 = thẳng phía trước, + = trái, - = phải.

    LiDAR của robot được lắp úp ngược, nên các góc của nó chạy theo chiều ngược lại,
    bắt đầu từ phía sau. Lấy 180 độ trừ góc quét sẽ sửa được cả hai.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # đưa về khoảng -180..180 độ


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Tìm điểm gần nhất trong vùng hình nón phía trước robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'đang theo: {closest:.2f} m ở góc {math.degrees(angle):4.0f} độ')
            # Chạy để thu hẹp khoảng cách (lùi lại nếu quá gần) và lái về phía mục tiêu.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # không thấy gì: dừng


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # tự xử lý Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # dừng bánh xe trước khi thoát
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
