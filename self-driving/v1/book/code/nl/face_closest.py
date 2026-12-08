"""Draai op de plaats naar het dichtstbijzijnde object binnen 25 cm.

Start in de container van de robotsoftware:  python3 face_closest.py
Stop met Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # meter: negeer alles wat verder weg is
TURN_SPEED = 1.0     # radialen per seconde, hoogstens
ON_TARGET = math.radians(5)  # dichtbij genoeg: stop met draaien


def robot_angle(scan, i):
    """Hoek van scanpunt i zoals de robot het ziet: 0 = recht vooruit, + = links, - = rechts.

    De LiDAR van de robot zit ondersteboven, dus zijn hoeken lopen de andere kant op
    en beginnen aan de achterkant. 180 graden min de scanhoek corrigeert beide.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # terugbrengen naar -180..180 graden


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Zoek het dichtstbijzijnde geldige punt binnen MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'dichtstbij: {closest:.2f} m op {math.degrees(angle):4.0f} graden')
            if abs(angle) > ON_TARGET:
                # Draai ernaartoe: naar links bij positieve hoeken, naar rechts bij negatieve.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # een lege Twist betekent "stop"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C handelen we zelf af
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # stop de wielen voordat het programma eindigt
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
