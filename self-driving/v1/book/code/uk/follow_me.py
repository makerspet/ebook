"""Їде за найближчим об’єктом перед роботом, тримаючись на відстані 40 cm.

Запускайте в контейнері програмного забезпечення робота:  python3 follow_me.py
Зупинка: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # метри: на якій відстані триматися позаду
SEE_DISTANCE = 1.00    # метри: усе, що далі, ігноруємо
SEE_ANGLE = math.radians(30)  # дивимося на 30 градусів в обидва боки від напрямку вперед
MAX_SPEED = 0.15       # метри за секунду
MAX_TURN = 1.0         # радіани за секунду


def robot_angle(scan, i):
    """Кут точки скану i з погляду робота: 0 = прямо вперед, + = ліворуч, - = праворуч.

    LiDAR робота встановлено догори дном, тому його кути відлічуються у зворотному
    напрямку й починаються ззаду. 180 градусів мінус кут скану виправляє обидві речі.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # зводимо до -180..180°


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Шукаємо найближчу точку в конусі перед роботом.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'йду слідом: {closest:.2f} m під кутом {math.degrees(angle):4.0f}°')
            # Їдемо, щоб скоротити відстань (назад, якщо надто близько), і кермуємо до цілі.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # нічого не видно: стоп


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C обробляємо самі
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # зупиняємо колеса перед виходом
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
