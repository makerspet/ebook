"""Tourne sur place pour faire face à l'objet le plus proche, à moins de 25 cm.

À lancer dans le conteneur du logiciel du robot :  python3 face_closest.py
Arrêt avec Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # mètres : ignore tout ce qui est plus loin
TURN_SPEED = 1.0     # radians par seconde, au maximum
ON_TARGET = math.radians(5)  # assez proche : arrête de tourner


def robot_angle(scan, i):
    """Angle du point i du scan vu par le robot : 0 = droit devant, + = gauche, - = droite.

    Le LiDAR du robot est monté à l'envers : ses angles tournent donc dans l'autre sens
    et partent de l'arrière. 180 degrés moins l'angle du scan corrige les deux.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ramène entre -180 et 180 degrés


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Cherche le point valide le plus proche, à moins de MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'le plus proche : {closest:.2f} m à {math.degrees(angle):4.0f} degrés')
            if abs(angle) > ON_TARGET:
                # Tourne vers lui : à gauche pour un angle positif, à droite pour un négatif.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist vide signifie « stop »


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # on gère Ctrl+C nous-mêmes
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # arrête les roues avant de quitter
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
