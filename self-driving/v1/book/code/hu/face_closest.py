"""Helyben fordul, hogy a 25 cm-en belüli legközelebbi tárgy felé nézzen.

A robotszoftver konténerében futtasd:  python3 face_closest.py
Leállítás: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # méter: a távolabbi tárgyakat figyelmen kívül hagyja
TURN_SPEED = 1.0     # radián másodpercenként, legfeljebb
ON_TARGET = math.radians(5)  # elég pontos: abbahagyja a fordulást


def robot_angle(scan, i):
    """Az i-edik szkenpont szöge a robot felől nézve: 0 = egyenesen előre, + = balra, - = jobbra.

    A robot LiDAR-ja fejjel lefelé van felszerelve, ezért a szögei fordított irányban nőnek,
    és hátulról indulnak. 180 fok mínusz a szken szöge mindkettőt korrigálja.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 fok közé hozza


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # A MAX_DISTANCE-en belüli legközelebbi érvényes pont keresése.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'legközelebbi: {closest:.2f} m, irány: {math.degrees(angle):4.0f} fok')
            if abs(angle) > ON_TARGET:
                # Fordulás felé: pozitív szögnél balra, negatívnál jobbra.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # az üres Twist jelentése: „állj”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # a Ctrl+C-t magunk kezeljük
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # kilépés előtt megállítja a kerekeket
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
