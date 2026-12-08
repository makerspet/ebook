"""يدور الروبوت في مكانه ليواجه أقرب جسم ضمن 25 cm.

شغّله داخل حاوية برمجيات الروبوت:  python3 face_closest.py
أوقفه بالضغط على Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # بالمتر: تجاهل كل ما هو أبعد
TURN_SPEED = 1.0     # بالراديان في الثانية، كحد أقصى
ON_TARGET = math.radians(5)  # قريب بما يكفي: توقف عن الدوران


def robot_angle(scan, i):
    """زاوية النقطة i من المسح كما يراها الروبوت: 0 = إلى الأمام مباشرةً، + = يسار، - = يمين.

    مستشعر LiDAR في الروبوت مركّب مقلوبًا، لذا تسير زواياه في الاتجاه المعاكس
    وتبدأ من الخلف. طرح زاوية المسح من 180 درجة يصحّح الأمرين معًا.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # أعِدها إلى المدى من -180 إلى 180 درجة


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # ابحث عن أقرب نقطة صالحة ضمن MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'الأقرب: {closest:.2f} m عند {math.degrees(angle):4.0f} درجة')
            if abs(angle) > ON_TARGET:
                # استدر نحوه: يسارًا للزوايا الموجبة، ويمينًا للسالبة.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # رسالة Twist فارغة تعني «توقف»


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # نعالج Ctrl+C بأنفسنا
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # أوقف العجلات قبل الخروج
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
