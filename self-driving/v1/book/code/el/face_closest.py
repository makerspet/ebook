"""Στρίβει επί τόπου προς το πιο κοντινό αντικείμενο σε απόσταση έως 25 cm.

Τρέξτε το μέσα στο κοντέινερ του λογισμικού του ρομπότ:  python3 face_closest.py
Σταματήστε το με Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # μέτρα: αγνοεί ό,τι είναι πιο μακριά
TURN_SPEED = 1.0     # ακτίνια ανά δευτερόλεπτο, το πολύ
ON_TARGET = math.radians(5)  # αρκετά κοντά: σταματά να στρίβει


def robot_angle(scan, i):
    """Γωνία του σημείου i της σάρωσης για το ρομπότ: 0 = ευθεία μπροστά, + = αριστερά, - = δεξιά.

    Το LiDAR του ρομπότ είναι τοποθετημένο ανάποδα, οπότε οι γωνίες του μετρούν αντίστροφα
    και ξεκινούν από πίσω. Οι 180 μοίρες μείον τη γωνία της σάρωσης διορθώνουν και τα δύο.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # αναγωγή στο διάστημα -180..180 μοίρες


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Βρίσκει το πιο κοντινό έγκυρο σημείο σε απόσταση έως MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'πιο κοντινό: {closest:.2f} m στις {math.degrees(angle):4.0f} μοίρες')
            if abs(angle) > ON_TARGET:
                # Στρίβει προς αυτό: αριστερά για θετικές γωνίες, δεξιά για αρνητικές.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # ένα κενό Twist σημαίνει «στάση»


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # χειριζόμαστε μόνοι μας το Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # σταματά τους τροχούς πριν από την έξοδο
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
