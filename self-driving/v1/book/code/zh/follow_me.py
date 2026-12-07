"""跟随机器人前方最近的物体，保持 40 cm 的距离。

在机器人软件的容器中运行：  python3 follow_me.py
按 Ctrl+C 停止。
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # 米：跟在后面保持的距离
SEE_DISTANCE = 1.00    # 米：忽略更远的一切
SEE_ANGLE = math.radians(30)  # 看正前方左右各 30 度的范围
MAX_SPEED = 0.15       # 米/秒
MAX_TURN = 1.0         # 弧度/秒


def robot_angle(scan, i):
    """扫描点 i 在机器人看来的角度：0 = 正前方，+ = 左，- = 右。

    机器人的激光雷达是倒装的，所以它的角度方向相反，
    而且从后方开始计算。用 180 度减去扫描角度，两个问题一并解决。
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # 归一化到 -180..180 度


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # 在机器人前方的扇形范围内找出最近的点。
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'跟随：{closest:.2f} m，角度 {math.degrees(angle):4.0f} 度')
            # 前进以缩小距离（太近就后退），同时转向目标。
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # 视野里没有东西：停止


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # 由我们自己处理 Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 退出前让车轮停下
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
