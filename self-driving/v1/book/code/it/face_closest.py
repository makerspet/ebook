"""Gira sul posto per mettersi di fronte all'oggetto più vicino entro 25 cm.

Eseguilo dentro il container del software del robot:  python3 face_closest.py
Fermalo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metri: ignora tutto ciò che è più lontano
TURN_SPEED = 1.0     # radianti al secondo, al massimo
ON_TARGET = math.radians(5)  # abbastanza allineato: smetti di girare


def robot_angle(scan, i):
    """Angolo del punto i della scansione visto dal robot: 0 = dritto davanti, + = sinistra, - = destra.

    Il LiDAR del robot è montato capovolto, quindi i suoi angoli girano nel verso opposto
    e partono da dietro. 180 gradi meno l'angolo della scansione corregge entrambe le cose.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # riporta nell'intervallo -180..180 gradi


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Trova il punto valido più vicino entro MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'più vicino: {closest:.2f} m a {math.degrees(angle):4.0f} gradi')
            if abs(angle) > ON_TARGET:
                # Gira verso l'oggetto: a sinistra per angoli positivi, a destra per quelli negativi.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist vuoto significa "fermati"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # gestiamo noi Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # ferma le ruote prima di uscire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
