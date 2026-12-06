"""Gira en el sitio para quedar de frente al objeto más cercano a menos de 25 cm.

Ejecútalo dentro del contenedor del software del robot:  python3 face_closest.py
Detenlo con Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metros: ignora todo lo que esté más lejos
TURN_SPEED = 1.0     # radianes por segundo, como máximo
ON_TARGET = math.radians(5)  # suficientemente cerca: deja de girar


def robot_angle(scan, i):
    """Ángulo del punto i del escaneo visto desde el robot: 0 = de frente, + = izquierda, - = derecha.

    El LiDAR del robot está montado boca abajo, así que sus ángulos van en sentido contrario
    y empiezan desde atrás. 180 grados menos el ángulo del escaneo corrige ambas cosas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta al rango -180..180 grados


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Busca el punto válido más cercano dentro de MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'más cercano: {closest:.2f} m a {math.degrees(angle):4.0f} grados')
            if abs(angle) > ON_TARGET:
                # Gira hacia él: a la izquierda con ángulos positivos, a la derecha con negativos.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist vacío significa "detente"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # manejamos Ctrl+C nosotros mismos
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # detiene las ruedas antes de salir
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
