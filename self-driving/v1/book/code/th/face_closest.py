"""หมุนอยู่กับที่ให้หันหน้าไปทางวัตถุที่ใกล้ที่สุดภายในระยะ 25 cm

รันภายในคอนเทนเนอร์ของซอฟต์แวร์หุ่นยนต์:  python3 face_closest.py
หยุดด้วย Ctrl+C
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # เมตร: ไม่สนใจสิ่งที่อยู่ไกลกว่านี้
TURN_SPEED = 1.0     # เรเดียนต่อวินาที สูงสุด
ON_TARGET = math.radians(5)  # ใกล้พอแล้ว: หยุดหมุน


def robot_angle(scan, i):
    """มุมของจุดสแกนที่ i เมื่อมองจากหุ่นยนต์: 0 = ตรงไปข้างหน้า, + = ซ้าย, - = ขวา

    LiDAR ของหุ่นยนต์ติดตั้งกลับหัว มุมของมันจึงวนกลับทิศ
    และเริ่มจากด้านหลัง 180 องศาลบด้วยมุมของสแกนจะแก้ได้ทั้งสองอย่าง
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ปรับให้อยู่ในช่วง -180..180 องศา


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # หาจุดที่ใช้ได้ซึ่งใกล้ที่สุดภายใน MAX_DISTANCE
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'ใกล้ที่สุด: {closest:.2f} m ที่ {math.degrees(angle):4.0f} องศา')
            if abs(angle) > ON_TARGET:
                # หมุนเข้าหาวัตถุ: มุมบวกหมุนซ้าย มุมลบหมุนขวา
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # Twist ว่างหมายถึง "หยุด"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # เราจัดการ Ctrl+C เอง
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # หยุดล้อก่อนออกจากโปรแกรม
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
