"""Завърта се на място към най-близкия обект в рамките на 25 cm.

Стартирайте в контейнера на софтуера на робота:  python3 face_closest.py
Спиране с Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # метри: всичко по-далеч се пренебрегва
TURN_SPEED = 1.0     # радиани в секунда, най-много
ON_TARGET = math.radians(5)  # достатъчно близо: спри завиването


def robot_angle(scan, i):
    """Ъгъл на точка i от сканирането, както я вижда роботът: 0 = право напред, + = ляво, - = дясно.

    LiDAR-ът на робота е монтиран обърнат, затова ъглите му вървят в обратна посока
    и започват отзад. 180 градуса минус ъгъла от сканирането оправя и двете.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # свежда до -180..180 градуса


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Намери най-близката валидна точка в рамките на MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'най-близо: {closest:.2f} m при {math.degrees(angle):4.0f} градуса')
            if abs(angle) > ON_TARGET:
                # Завий към него: наляво при положителен ъгъл, надясно при отрицателен.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # празен Twist означава „стоп“


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # сами обработваме Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # спри колелата преди изход
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
