"""ตามวัตถุที่ใกล้ที่สุดด้านหน้าหุ่นยนต์ โดยเว้นระยะ 40 cm

รันภายในคอนเทนเนอร์ของซอฟต์แวร์หุ่นยนต์:  python3 follow_me.py
หยุดด้วย Ctrl+C
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # เมตร: ระยะที่ตามอยู่ข้างหลัง
SEE_DISTANCE = 1.00    # เมตร: ไม่สนใจสิ่งที่อยู่ไกลกว่านี้
SEE_ANGLE = math.radians(30)  # มองข้างละ 30 องศาจากแนวตรงข้างหน้า
MAX_SPEED = 0.15       # เมตรต่อวินาที
MAX_TURN = 1.0         # เรเดียนต่อวินาที


def robot_angle(scan, i):
    """มุมของจุดสแกนที่ i เมื่อมองจากหุ่นยนต์: 0 = ตรงไปข้างหน้า, + = ซ้าย, - = ขวา

    LiDAR ของหุ่นยนต์ติดตั้งกลับหัว มุมของมันจึงวนกลับทิศ
    และเริ่มจากด้านหลัง 180 องศาลบด้วยมุมของสแกนจะแก้ได้ทั้งสองอย่าง
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ปรับให้อยู่ในช่วง -180..180 องศา


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # หาจุดที่ใกล้ที่สุดในกรวยด้านหน้าหุ่นยนต์
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'กำลังตาม: {closest:.2f} m ที่ {math.degrees(angle):4.0f} องศา')
            # ขับเพื่อปิดระยะห่าง (ถอยถ้าใกล้เกินไป) และเลี้ยวเข้าหาเป้าหมาย
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # ไม่เห็นอะไรเลย: หยุด


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # เราจัดการ Ctrl+C เอง
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # หยุดล้อก่อนออกจากโปรแกรม
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
