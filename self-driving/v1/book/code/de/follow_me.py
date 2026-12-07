"""Folgt dem nächsten Objekt vor dem Roboter und hält 40 cm Abstand.

Im Container der Robotersoftware ausführen:  python3 follow_me.py
Mit Ctrl+C beenden.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # Meter: wie weit dahinter bleiben
SEE_DISTANCE = 1.00    # Meter: alles, was weiter weg ist, ignorieren
SEE_ANGLE = math.radians(30)  # 30 Grad nach jeder Seite von geradeaus schauen
MAX_SPEED = 0.15       # Meter pro Sekunde
MAX_TURN = 1.0         # Radiant pro Sekunde


def robot_angle(scan, i):
    """Winkel von Scanpunkt i aus Sicht des Roboters: 0 = geradeaus, + = links, - = rechts.

    Der LiDAR des Roboters ist kopfüber montiert, deshalb laufen seine Winkel andersherum
    und beginnen hinten. 180 Grad minus Scanwinkel korrigiert beides.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # auf -180..180 Grad umrechnen


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Den nächsten Punkt im Kegel vor dem Roboter suchen.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'folge: {closest:.2f} m bei {math.degrees(angle):4.0f} Grad')
            # Fahren, um den Abstand zu schließen (zurück, wenn zu nah), und zum Ziel lenken.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nichts in Sicht: anhalten


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C behandeln wir selbst
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # vor dem Beenden die Räder anhalten
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
