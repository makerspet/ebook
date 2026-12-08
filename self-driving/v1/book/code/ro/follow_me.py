"""Urmează cel mai apropiat obiect din fața robotului, păstrând o distanță de 40 cm.

Se rulează în containerul software-ului robotului:  python3 follow_me.py
Oprire cu Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metri: la ce distanță rămâne în urmă
SEE_DISTANCE = 1.00    # metri: ignoră tot ce e mai departe
SEE_ANGLE = math.radians(30)  # privește 30 de grade de fiecare parte a direcției înainte
MAX_SPEED = 0.15       # metri pe secundă
MAX_TURN = 1.0         # radiani pe secundă


def robot_angle(scan, i):
    """Unghiul punctului i din scanare, văzut de robot: 0 = drept înainte, + = stânga, - = dreapta.

    LiDAR-ul robotului este montat cu capul în jos, așa că unghiurile lui merg în sens invers
    și pornesc din spate. 180 de grade minus unghiul scanării le corectează pe amândouă.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # aduce în intervalul -180..180 de grade


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Caută cel mai apropiat punct din conul din fața robotului.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'urmăresc: {closest:.2f} m la {math.degrees(angle):4.0f} grade')
            # Înaintează ca să reducă distanța (dă înapoi dacă e prea aproape) și virează spre țintă.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nimic în raza vizuală: stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # tratăm noi Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # oprește roțile înainte de ieșire
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
