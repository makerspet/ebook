"""रोबोट के सामने सबसे नज़दीकी वस्तु के पीछे चलता है, 40 cm की दूरी रखते हुए।

रोबोट सॉफ़्टवेयर के कंटेनर के अंदर चलाएँ:  python3 follow_me.py
Ctrl+C से रोकें।
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # मीटर: पीछे कितनी दूरी रखनी है
SEE_DISTANCE = 1.00    # मीटर: इससे दूर की हर चीज़ को अनदेखा करें
SEE_ANGLE = math.radians(30)  # ठीक सामने से दोनों ओर 30 डिग्री तक देखें
MAX_SPEED = 0.15       # मीटर प्रति सेकंड
MAX_TURN = 1.0         # रेडियन प्रति सेकंड


def robot_angle(scan, i):
    """रोबोट के हिसाब से स्कैन पॉइंट i का कोण: 0 = ठीक सामने, + = बाएँ, - = दाएँ।

    रोबोट का LiDAR उल्टा लगा है, इसलिए उसके कोण उल्टी दिशा में चलते हैं
    और पीछे से शुरू होते हैं। 180 डिग्री में से स्कैन का कोण घटाने से दोनों ठीक हो जाते हैं।
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 डिग्री के बीच लाएँ


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # रोबोट के सामने वाले कोन में सबसे नज़दीकी पॉइंट ढूँढें।
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'पीछा कर रहा है: {closest:.2f} m, कोण {math.degrees(angle):4.0f} डिग्री')
            # दूरी कम करने के लिए चलें (बहुत पास हो तो पीछे हटें) और लक्ष्य की ओर मुड़ें।
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # कुछ दिख नहीं रहा: रुकें


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C को हम खुद संभालते हैं
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # बाहर निकलने से पहले पहिये रोकें
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
