"""25 cm के अंदर सबसे नज़दीकी वस्तु की ओर अपनी जगह पर मुड़ता है।

रोबोट सॉफ़्टवेयर के कंटेनर के अंदर चलाएँ:  python3 face_closest.py
Ctrl+C से रोकें।
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # मीटर: इससे दूर की हर चीज़ को अनदेखा करें
TURN_SPEED = 1.0     # रेडियन प्रति सेकंड, अधिकतम
ON_TARGET = math.radians(5)  # काफ़ी पास: मुड़ना बंद करें


def robot_angle(scan, i):
    """रोबोट के हिसाब से स्कैन पॉइंट i का कोण: 0 = ठीक सामने, + = बाएँ, - = दाएँ।

    रोबोट का LiDAR उल्टा लगा है, इसलिए उसके कोण उल्टी दिशा में चलते हैं
    और पीछे से शुरू होते हैं। 180 डिग्री में से स्कैन का कोण घटाने से दोनों ठीक हो जाते हैं।
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 डिग्री के बीच लाएँ


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # MAX_DISTANCE के अंदर सबसे नज़दीकी सही पॉइंट ढूँढें।
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'सबसे नज़दीकी: {closest:.2f} m, कोण {math.degrees(angle):4.0f} डिग्री')
            if abs(angle) > ON_TARGET:
                # उसकी ओर मुड़ें: धनात्मक कोण पर बाएँ, ऋणात्मक पर दाएँ।
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # खाली Twist का मतलब है "रुको"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C को हम खुद संभालते हैं
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # बाहर निकलने से पहले पहिये रोकें
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
