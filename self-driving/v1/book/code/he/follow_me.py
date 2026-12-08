"""מעקב אחרי העצם הקרוב ביותר מול הרובוט, במרחק קבוע של 40 cm.

להרצה בתוך הקונטיינר של תוכנת הרובוט:  python3 follow_me.py
לעצירה: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # מטרים: כמה רחוק להישאר מאחור
SEE_DISTANCE = 1.00    # מטרים: מתעלמים מכל מה שרחוק יותר
SEE_ANGLE = math.radians(30)  # מסתכלים 30 מעלות לכל צד מהכיוון ישר קדימה
MAX_SPEED = 0.15       # מטרים לשנייה
MAX_TURN = 1.0         # רדיאנים לשנייה


def robot_angle(scan, i):
    """הזווית של נקודת הסריקה i כפי שהרובוט רואה אותה: 0 = ישר קדימה, + = שמאלה, - = ימינה.

    ה-LiDAR של הרובוט מורכב הפוך, ולכן הזוויות שלו רצות בכיוון ההפוך ומתחילות
    מאחור. 180 מעלות פחות זווית הסריקה מתקן את שני הדברים.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # החזרה לטווח -180 עד 180 מעלות


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # חיפוש הנקודה הקרובה ביותר בתוך החרוט שמול הרובוט.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'במעקב: {closest:.2f} m, {math.degrees(angle):4.0f} מעלות')
            # נסיעה לסגירת הפער (נסיעה לאחור אם קרוב מדי) והיגוי לכיוון המטרה.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # אין כלום בטווח הראייה: עצירה


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # מטפלים ב-Ctrl+C בעצמנו
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # עצירת הגלגלים לפני היציאה
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
