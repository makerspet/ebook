"""Ακολουθεί το πιο κοντινό αντικείμενο μπροστά από το ρομπότ, σε απόσταση 40 cm.

Τρέξτε το μέσα στο κοντέινερ του λογισμικού του ρομπότ:  python3 follow_me.py
Σταματήστε το με Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # μέτρα: πόσο πίσω από τον στόχο να μένει
SEE_DISTANCE = 1.00    # μέτρα: αγνοεί ό,τι είναι πιο μακριά
SEE_ANGLE = math.radians(30)  # κοιτάζει 30 μοίρες δεξιά και αριστερά από την ευθεία
MAX_SPEED = 0.15       # μέτρα ανά δευτερόλεπτο
MAX_TURN = 1.0         # ακτίνια ανά δευτερόλεπτο


def robot_angle(scan, i):
    """Γωνία του σημείου i της σάρωσης για το ρομπότ: 0 = ευθεία μπροστά, + = αριστερά, - = δεξιά.

    Το LiDAR του ρομπότ είναι τοποθετημένο ανάποδα, οπότε οι γωνίες του μετρούν αντίστροφα
    και ξεκινούν από πίσω. Οι 180 μοίρες μείον τη γωνία της σάρωσης διορθώνουν και τα δύο.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # αναγωγή στο διάστημα -180..180 μοίρες


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Βρίσκει το πιο κοντινό σημείο μέσα στον κώνο μπροστά από το ρομπότ.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'ακολουθώ: {closest:.2f} m στις {math.degrees(angle):4.0f} μοίρες')
            # Κινείται για να κλείσει το κενό (όπισθεν αν είναι πολύ κοντά) και στρίβει προς τον στόχο.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # τίποτα στο οπτικό πεδίο: στάση


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # χειριζόμαστε μόνοι μας το Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # σταματά τους τροχούς πριν από την έξοδο
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
