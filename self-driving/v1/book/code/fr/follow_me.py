"""Suit l'objet le plus proche devant le robot, en restant à 40 cm.

À lancer dans le conteneur du logiciel du robot :  python3 follow_me.py
Arrêt avec Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # mètres : distance à garder derrière la cible
SEE_DISTANCE = 1.00    # mètres : ignore tout ce qui est plus loin
SEE_ANGLE = math.radians(30)  # regarde 30 degrés de chaque côté de l'axe
MAX_SPEED = 0.15       # mètres par seconde
MAX_TURN = 1.0         # radians par seconde


def robot_angle(scan, i):
    """Angle du point i du scan vu par le robot : 0 = droit devant, + = gauche, - = droite.

    Le LiDAR du robot est monté à l'envers : ses angles tournent donc dans l'autre sens
    et partent de l'arrière. 180 degrés moins l'angle du scan corrige les deux.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ramène entre -180 et 180 degrés


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Cherche le point le plus proche dans le cône devant le robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'suivi : {closest:.2f} m à {math.degrees(angle):4.0f} degrés')
            # Avance pour réduire l'écart (recule si trop près) et braque vers la cible.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # rien en vue : stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # on gère Ctrl+C nous-mêmes
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # arrête les roues avant de quitter
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
