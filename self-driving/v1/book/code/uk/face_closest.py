"""Повертається на місці до найближчого об’єкта в межах 25 cm.

Запускайте в контейнері програмного забезпечення робота:  python3 face_closest.py
Зупинка: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # метри: усе, що далі, ігноруємо
TURN_SPEED = 1.0     # радіани за секунду, не більше
ON_TARGET = math.radians(5)  # достатньо точно: припиняємо поворот


def robot_angle(scan, i):
    """Кут точки скану i з погляду робота: 0 = прямо вперед, + = ліворуч, - = праворуч.

    LiDAR робота встановлено догори дном, тому його кути відлічуються у зворотному
    напрямку й починаються ззаду. 180 градусів мінус кут скану виправляє обидві речі.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # зводимо до -180..180°


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Шукаємо найближчу коректну точку в межах MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'найближче: {closest:.2f} m під кутом {math.degrees(angle):4.0f}°')
            if abs(angle) > ON_TARGET:
                # Повертаємо до нього: ліворуч для додатних кутів, праворуч для від’ємних.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # порожній Twist означає «стоп»


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C обробляємо самі
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # зупиняємо колеса перед виходом
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
