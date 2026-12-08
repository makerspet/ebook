"""Se rotește pe loc spre cel mai apropiat obiect aflat la cel mult 25 cm.

Se rulează în containerul software-ului robotului:  python3 face_closest.py
Oprire cu Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metri: ignoră tot ce e mai departe
TURN_SPEED = 1.0     # radiani pe secundă, cel mult
ON_TARGET = math.radians(5)  # destul de aproape: oprește rotirea


def robot_angle(scan, i):
    """Unghiul punctului i din scanare, văzut de robot: 0 = drept înainte, + = stânga, - = dreapta.

    LiDAR-ul robotului este montat cu capul în jos, așa că unghiurile lui merg în sens invers
    și pornesc din spate. 180 de grade minus unghiul scanării le corectează pe amândouă.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # aduce în intervalul -180..180 de grade


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Caută cel mai apropiat punct valid aflat la cel mult MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'cel mai apropiat: {closest:.2f} m la {math.degrees(angle):4.0f} grade')
            if abs(angle) > ON_TARGET:
                # Se rotește spre el: la stânga pentru unghiuri pozitive, la dreapta pentru negative.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # un Twist gol înseamnă „stop”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # tratăm noi Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # oprește roțile înainte de ieșire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
