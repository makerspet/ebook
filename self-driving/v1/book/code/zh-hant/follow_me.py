"""跟著機器人前方最近的物體，保持 40 cm 的距離。

在機器人軟體的容器中執行：  python3 follow_me.py
按 Ctrl+C 停止。
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # 公尺：跟在後面要保持的距離
SEE_DISTANCE = 1.00    # 公尺：忽略比這更遠的東西
SEE_ANGLE = math.radians(30)  # 看正前方左右各 30 度的範圍
MAX_SPEED = 0.15       # 公尺/秒
MAX_TURN = 1.0         # 弧度/秒


def robot_angle(scan, i):
    """機器人看到的掃描點 i 的角度：0 = 正前方，+ = 左，- = 右。

    機器人的光達是倒裝的，所以它的角度方向相反，而且從後方開始算。
    用 180 度減去掃描角度，兩個問題一次解決。
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # 換算到 -180..180 度


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # 找出機器人前方錐形範圍內最近的點。
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'跟隨中：{closest:.2f} m，方向 {math.degrees(angle):4.0f} 度')
            # 前進以縮短距離（太近就後退），並轉向目標。
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # 範圍內沒有東西：停止


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # 由我們自己處理 Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 結束前先讓車輪停下
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
