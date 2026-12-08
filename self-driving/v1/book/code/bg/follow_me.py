"""Следва най-близкия обект пред робота, като стои на 40 cm от него.

Стартирайте в контейнера на софтуера на робота:  python3 follow_me.py
Спиране с Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # метри: на какво разстояние да стои отзад
SEE_DISTANCE = 1.00    # метри: всичко по-далеч се пренебрегва
SEE_ANGLE = math.radians(30)  # гледа на 30 градуса от всяка страна на правата напред
MAX_SPEED = 0.15       # метри в секунда
MAX_TURN = 1.0         # радиани в секунда


def robot_angle(scan, i):
    """Ъгъл на точка i от сканирането, както я вижда роботът: 0 = право напред, + = ляво, - = дясно.

    LiDAR-ът на робота е монтиран обърнат, затова ъглите му вървят в обратна посока
    и започват отзад. 180 градуса минус ъгъла от сканирането оправя и двете.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # свежда до -180..180 градуса


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Намери най-близката точка в конуса пред робота.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'следвам: {closest:.2f} m при {math.degrees(angle):4.0f} градуса')
            # Карай, за да скъсиш разстоянието (назад, ако е твърде близо), и завивай към целта.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # нищо не се вижда: стоп


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # сами обработваме Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # спри колелата преди изход
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
