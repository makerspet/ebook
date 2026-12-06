"""Sigue al objeto más cercano frente al robot, manteniéndose a 40 cm.

Ejecútalo dentro del contenedor del software del robot:  python3 follow_me.py
Detenlo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metros: a qué distancia quedarse detrás
SEE_DISTANCE = 1.00    # metros: ignora todo lo que esté más lejos
SEE_ANGLE = math.radians(30)  # mira 30 grados a cada lado del frente
MAX_SPEED = 0.15       # metros por segundo
MAX_TURN = 1.0         # radianes por segundo


def robot_angle(scan, i):
    """Ángulo del punto i del escaneo visto desde el robot: 0 = de frente, + = izquierda, - = derecha.

    El LiDAR del robot está montado boca abajo, así que sus ángulos van en sentido contrario
    y empiezan desde atrás. 180 grados menos el ángulo del escaneo corrige ambas cosas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta al rango -180..180 grados


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Busca el punto más cercano en el cono frente al robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'siguiendo: {closest:.2f} m a {math.degrees(angle):4.0f} grados')
            # Avanza para cerrar la distancia (retrocede si está demasiado cerca) y gira hacia el objetivo.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nada a la vista: detente


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # manejamos Ctrl+C nosotros mismos
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # detiene las ruedas antes de salir
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
