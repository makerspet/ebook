"""פנייה במקום אל העצם הקרוב ביותר, במרחק של עד 25 cm.

להרצה בתוך הקונטיינר של תוכנת הרובוט:  python3 face_closest.py
לעצירה: Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # מטרים: מתעלמים מכל מה שרחוק יותר
TURN_SPEED = 1.0     # רדיאנים לשנייה, לכל היותר
ON_TARGET = math.radians(5)  # קרוב מספיק: מפסיקים לפנות


def robot_angle(scan, i):
    """הזווית של נקודת הסריקה i כפי שהרובוט רואה אותה: 0 = ישר קדימה, + = שמאלה, - = ימינה.

    ה-LiDAR של הרובוט מורכב הפוך, ולכן הזוויות שלו רצות בכיוון ההפוך ומתחילות
    מאחור. 180 מעלות פחות זווית הסריקה מתקן את שני הדברים.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # החזרה לטווח -180 עד 180 מעלות


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # חיפוש הנקודה התקינה הקרובה ביותר בטווח MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'הכי קרוב: {closest:.2f} m, {math.degrees(angle):4.0f} מעלות')
            if abs(angle) > ON_TARGET:
                # פנייה אליו: שמאלה לזווית חיובית, ימינה לזווית שלילית.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # Twist ריק פירושו "עצירה"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # מטפלים ב-Ctrl+C בעצמנו
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # עצירת הגלגלים לפני היציאה
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
