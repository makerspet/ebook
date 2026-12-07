"""Segue l'oggetto più vicino davanti al robot, restando a 40 cm.

Eseguilo dentro il container del software del robot:  python3 follow_me.py
Fermalo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metri: a che distanza restare dietro
SEE_DISTANCE = 1.00    # metri: ignora tutto ciò che è più lontano
SEE_ANGLE = math.radians(30)  # guarda 30 gradi per lato rispetto al davanti
MAX_SPEED = 0.15       # metri al secondo
MAX_TURN = 1.0         # radianti al secondo


def robot_angle(scan, i):
    """Angolo del punto i della scansione visto dal robot: 0 = dritto davanti, + = sinistra, - = destra.

    Il LiDAR del robot è montato capovolto, quindi i suoi angoli girano nel verso opposto
    e partono da dietro. 180 gradi meno l'angolo della scansione corregge entrambe le cose.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # riporta nell'intervallo -180..180 gradi


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Trova il punto più vicino nel cono davanti al robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'seguo: {closest:.2f} m a {math.degrees(angle):4.0f} gradi')
            # Avanza per ridurre la distanza (arretra se è troppo vicino) e sterza verso il bersaglio.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # niente in vista: fermati


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # gestiamo noi Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # ferma le ruote prima di uscire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
