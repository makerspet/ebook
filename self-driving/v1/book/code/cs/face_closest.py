"""Otáčí se na místě k nejbližšímu předmětu do vzdálenosti 25 cm.

Spusťte v kontejneru se softwarem robota:  python3 face_closest.py
Ukončete klávesami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metry: cokoli dál se ignoruje
TURN_SPEED = 1.0     # radiány za sekundu, nejvýš
ON_TARGET = math.radians(5)  # dost přesně: přestat se otáčet


def robot_angle(scan, i):
    """Úhel bodu skenu i z pohledu robota: 0 = přímo vpřed, + = vlevo, - = vpravo.

    LiDAR robota je namontovaný vzhůru nohama, takže jeho úhly běží opačným směrem
    a začínají vzadu. Obojí napraví 180 stupňů minus úhel skenu.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # převod do rozsahu -180..180°


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Najdi nejbližší platný bod do vzdálenosti MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'nejbližší: {closest:.2f} m, úhel {math.degrees(angle):4.0f}°')
            if abs(angle) > ON_TARGET:
                # Otoč se k němu: doleva pro kladné úhly, doprava pro záporné.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # prázdný Twist znamená „stůj“


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C obsluhujeme sami
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # před ukončením zastav kola
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
