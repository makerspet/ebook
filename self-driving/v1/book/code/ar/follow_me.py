"""يتبع الروبوت أقرب جسم أمامه، محافظًا على مسافة 40 cm.

شغّله داخل حاوية برمجيات الروبوت:  python3 follow_me.py
أوقفه بالضغط على Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # بالمتر: المسافة التي يبقى عليها خلف الهدف
SEE_DISTANCE = 1.00    # بالمتر: تجاهل كل ما هو أبعد
SEE_ANGLE = math.radians(30)  # انظر 30 درجة إلى كل جانب من الاتجاه الأمامي
MAX_SPEED = 0.15       # بالمتر في الثانية
MAX_TURN = 1.0         # بالراديان في الثانية


def robot_angle(scan, i):
    """زاوية النقطة i من المسح كما يراها الروبوت: 0 = إلى الأمام مباشرةً، + = يسار، - = يمين.

    مستشعر LiDAR في الروبوت مركّب مقلوبًا، لذا تسير زواياه في الاتجاه المعاكس
    وتبدأ من الخلف. طرح زاوية المسح من 180 درجة يصحّح الأمرين معًا.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # أعِدها إلى المدى من -180 إلى 180 درجة


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # ابحث عن أقرب نقطة داخل المخروط أمام الروبوت.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'التتبع: {closest:.2f} m عند {math.degrees(angle):4.0f} درجة')
            # تقدّم لتقليص المسافة (وتراجع إن كنت قريبًا جدًا) ووجّه نحو الهدف.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # لا شيء في مجال الرؤية: توقف


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # نعالج Ctrl+C بأنفسنا
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # أوقف العجلات قبل الخروج
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
