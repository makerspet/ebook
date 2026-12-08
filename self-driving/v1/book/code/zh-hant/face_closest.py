"""原地轉向，面向 25 cm 內最近的物體。

在機器人軟體的容器中執行：  python3 face_closest.py
按 Ctrl+C 停止。
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # 公尺：忽略比這更遠的東西
TURN_SPEED = 1.0     # 弧度/秒，最大值
ON_TARGET = math.radians(5)  # 夠接近了：停止轉向


def robot_angle(scan, i):
    """機器人看到的掃描點 i 的角度：0 = 正前方，+ = 左，- = 右。

    機器人的光達是倒裝的，所以它的角度方向相反，而且從後方開始算。
    用 180 度減去掃描角度，兩個問題一次解決。
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # 換算到 -180..180 度


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # 找出 MAX_DISTANCE 內最近的有效點。
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'最近的物體：{closest:.2f} m，方向 {math.degrees(angle):4.0f} 度')
            if abs(angle) > ON_TARGET:
                # 轉向它：角度為正就往左轉，為負就往右轉。
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # 空的 Twist 代表「停止」


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # 由我們自己處理 Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 結束前先讓車輪停下
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
