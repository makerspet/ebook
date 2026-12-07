"""Segue o objeto mais próximo à frente do robô, mantendo 40 cm de distância.

Execute dentro do contêiner do software do robô:  python3 follow_me.py
Pare com Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metros: a que distância ficar atrás
SEE_DISTANCE = 1.00    # metros: ignora tudo o que estiver mais longe
SEE_ANGLE = math.radians(30)  # olha 30 graus para cada lado a partir da frente
MAX_SPEED = 0.15       # metros por segundo
MAX_TURN = 1.0         # radianos por segundo


def robot_angle(scan, i):
    """Ângulo do ponto i da varredura visto pelo robô: 0 = em frente, + = esquerda, - = direita.

    O LiDAR do robô é montado de cabeça para baixo, então seus ângulos correm no sentido contrário
    e começam por trás. 180 graus menos o ângulo da varredura corrige as duas coisas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta à faixa -180..180 graus


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Encontra o ponto mais próximo no cone à frente do robô.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'seguindo: {closest:.2f} m a {math.degrees(angle):4.0f} graus')
            # Anda para reduzir a distância (dá ré se estiver perto demais) e vira na direção do alvo.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nada à vista: pare


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # nós mesmos tratamos o Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # para as rodas antes de sair
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
