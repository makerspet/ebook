"""Podąża za najbliższym obiektem przed robotem, trzymając się 40 cm od niego.

Uruchom w kontenerze z oprogramowaniem robota:  python3 follow_me.py
Zatrzymaj klawiszami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metry: w jakiej odległości jechać za celem
SEE_DISTANCE = 1.00    # metry: wszystko dalej jest pomijane
SEE_ANGLE = math.radians(30)  # patrz 30 stopni w każdą stronę od kierunku na wprost
MAX_SPEED = 0.15       # metry na sekundę
MAX_TURN = 1.0         # radiany na sekundę


def robot_angle(scan, i):
    """Kąt punktu i skanu widziany przez robota: 0 = prosto przed nim, + = w lewo, - = w prawo.

    LiDAR robota jest zamontowany do góry nogami, więc jego kąty biegną w przeciwną stronę
    i zaczynają się z tyłu. 180 stopni minus kąt skanu naprawia oba problemy.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # sprowadź do zakresu od -180 do 180 stopni


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Znajdź najbliższy punkt w stożku przed robotem.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'podążam: {closest:.2f} m, kąt {math.degrees(angle):4.0f}°')
            # Jedź, aby zmniejszyć odstęp (cofnij się, gdy za blisko), i skręcaj w stronę celu.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nic w zasięgu wzroku: stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # sami obsługujemy Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # zatrzymaj koła przed wyjściem
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
