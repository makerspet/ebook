"""Követi a robot előtti legközelebbi tárgyat, 40 cm távolságot tartva.

A robotszoftver konténerében futtasd:  python3 follow_me.py
Leállítás: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # méter: ekkora távolságból követ
SEE_DISTANCE = 1.00    # méter: a távolabbi tárgyakat figyelmen kívül hagyja
SEE_ANGLE = math.radians(30)  # az egyenes iránytól 30 fokig néz mindkét oldalra
MAX_SPEED = 0.15       # méter másodpercenként
MAX_TURN = 1.0         # radián másodpercenként


def robot_angle(scan, i):
    """Az i-edik szkenpont szöge a robot felől nézve: 0 = egyenesen előre, + = balra, - = jobbra.

    A robot LiDAR-ja fejjel lefelé van felszerelve, ezért a szögei fordított irányban nőnek,
    és hátulról indulnak. 180 fok mínusz a szken szöge mindkettőt korrigálja.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 fok közé hozza


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # A legközelebbi pont keresése a robot előtti kúpban.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'követés: {closest:.2f} m, irány: {math.degrees(angle):4.0f} fok')
            # Behozza a lemaradást (ha túl közel van, tolat), és a cél felé kormányoz.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # semmi sincs a látómezőben: megáll


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # a Ctrl+C-t magunk kezeljük
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # kilépés előtt megállítja a kerekeket
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
