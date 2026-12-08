"""Volg het dichtstbijzijnde object voor de robot en blijf er 40 cm vandaan.

Start in de container van de robotsoftware:  python3 follow_me.py
Stop met Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # meter: hoe ver de robot erachter blijft
SEE_DISTANCE = 1.00    # meter: negeer alles wat verder weg is
SEE_ANGLE = math.radians(30)  # kijk 30 graden naar elke kant van recht vooruit
MAX_SPEED = 0.15       # meter per seconde
MAX_TURN = 1.0         # radialen per seconde


def robot_angle(scan, i):
    """Hoek van scanpunt i zoals de robot het ziet: 0 = recht vooruit, + = links, - = rechts.

    De LiDAR van de robot zit ondersteboven, dus zijn hoeken lopen de andere kant op
    en beginnen aan de achterkant. 180 graden min de scanhoek corrigeert beide.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # terugbrengen naar -180..180 graden


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Zoek het dichtstbijzijnde punt in de kegel voor de robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'volgen: {closest:.2f} m op {math.degrees(angle):4.0f} graden')
            # Rijd om de afstand te verkleinen (achteruit als het te dichtbij is) en stuur naar het object.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # niets in zicht: stop


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C handelen we zelf af
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # stop de wielen voordat het programma eindigt
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
