"""Dreht sich auf der Stelle zum nächsten Objekt innerhalb von 25 cm.

Im Container der Robotersoftware ausführen:  python3 face_closest.py
Mit Ctrl+C beenden.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # Meter: alles, was weiter weg ist, ignorieren
TURN_SPEED = 1.0     # Radiant pro Sekunde, höchstens
ON_TARGET = math.radians(5)  # nah genug: nicht mehr drehen


def robot_angle(scan, i):
    """Winkel von Scanpunkt i aus Sicht des Roboters: 0 = geradeaus, + = links, - = rechts.

    Der LiDAR des Roboters ist kopfüber montiert, deshalb laufen seine Winkel andersherum
    und beginnen hinten. 180 Grad minus Scanwinkel korrigiert beides.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # auf -180..180 Grad umrechnen


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Den nächsten gültigen Punkt innerhalb von MAX_DISTANCE suchen.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'am nächsten: {closest:.2f} m bei {math.degrees(angle):4.0f} Grad')
            if abs(angle) > ON_TARGET:
                # Dorthin drehen: bei positiven Winkeln nach links, bei negativen nach rechts.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # ein leerer Twist bedeutet "anhalten"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C behandeln wir selbst
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # vor dem Beenden die Räder anhalten
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
