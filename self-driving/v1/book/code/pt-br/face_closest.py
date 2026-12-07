"""Gira no lugar para ficar de frente para o objeto mais próximo a menos de 25 cm.

Execute dentro do contêiner do software do robô:  python3 face_closest.py
Pare com Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metros: ignora tudo o que estiver mais longe
TURN_SPEED = 1.0     # radianos por segundo, no máximo
ON_TARGET = math.radians(5)  # perto o bastante: para de girar


def robot_angle(scan, i):
    """Ângulo do ponto i da varredura visto pelo robô: 0 = em frente, + = esquerda, - = direita.

    O LiDAR do robô é montado de cabeça para baixo, então seus ângulos correm no sentido contrário
    e começam por trás. 180 graus menos o ângulo da varredura corrige as duas coisas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta à faixa -180..180 graus


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Encontra o ponto válido mais próximo dentro de MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'mais próximo: {closest:.2f} m a {math.degrees(angle):4.0f} graus')
            if abs(angle) > ON_TARGET:
                # Gira na direção dele: à esquerda com ângulos positivos, à direita com negativos.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # um Twist vazio significa "pare"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # nós mesmos tratamos o Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # para as rodas antes de sair
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
