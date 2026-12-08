"""Následuje nejbližší předmět před robotem a drží se 40 cm od něj.

Spusťte v kontejneru se softwarem robota:  python3 follow_me.py
Ukončete klávesami Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metry: jak daleko za cílem zůstat
SEE_DISTANCE = 1.00    # metry: cokoli dál se ignoruje
SEE_ANGLE = math.radians(30)  # dívat se 30 stupňů na každou stranu od přímého směru
MAX_SPEED = 0.15       # metry za sekundu
MAX_TURN = 1.0         # radiány za sekundu


def robot_angle(scan, i):
    """Úhel bodu skenu i z pohledu robota: 0 = přímo vpřed, + = vlevo, - = vpravo.

    LiDAR robota je namontovaný vzhůru nohama, takže jeho úhly běží opačným směrem
    a začínají vzadu. Obojí napraví 180 stupňů minus úhel skenu.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # převod do rozsahu -180..180°


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Najdi nejbližší bod ve výseči před robotem.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'sleduji: {closest:.2f} m, úhel {math.degrees(angle):4.0f}°')
            # Jeď tak, aby se mezera zmenšila (příliš blízko: couvej), a zatáčej k cíli.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nic v dohledu: stůj


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C obsluhujeme sami
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # před ukončením zastav kola
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
