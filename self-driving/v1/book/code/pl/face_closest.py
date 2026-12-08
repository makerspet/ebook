"""Obraca się w miejscu przodem do najbliższego obiektu w promieniu 25 cm.

Uruchom w kontenerze z oprogramowaniem robota:  python3 face_closest.py
Zatrzymaj klawiszami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metry: wszystko dalej jest pomijane
TURN_SPEED = 1.0     # radiany na sekundę, maksymalnie
ON_TARGET = math.radians(5)  # wystarczająco blisko celu: przestań się obracać


def robot_angle(scan, i):
    """Kąt punktu i skanu widziany przez robota: 0 = prosto przed nim, + = w lewo, - = w prawo.

    LiDAR robota jest zamontowany do góry nogami, więc jego kąty biegną w przeciwną stronę
    i zaczynają się z tyłu. 180 stopni minus kąt skanu naprawia oba problemy.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # sprowadź do zakresu od -180 do 180 stopni


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Znajdź najbliższy poprawny punkt bliżej niż MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'najbliższy: {closest:.2f} m, kąt {math.degrees(angle):4.0f}°')
            if abs(angle) > ON_TARGET:
                # Obróć się w jego stronę: w lewo dla kątów dodatnich, w prawo dla ujemnych.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # pusty Twist oznacza „stop”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # sami obsługujemy Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # zatrzymaj koła przed wyjściem
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
