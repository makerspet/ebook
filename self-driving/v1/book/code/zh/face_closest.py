"""原地转向，面对 25 cm 以内最近的物体。

在机器人软件的容器中运行：  python3 face_closest.py
按 Ctrl+C 停止。
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # 米：忽略更远的一切
TURN_SPEED = 1.0     # 弧度/秒，最大值
ON_TARGET = math.radians(5)  # 足够准了：停止转向


def robot_angle(scan, i):
    """扫描点 i 在机器人看来的角度：0 = 正前方，+ = 左，- = 右。

    机器人的激光雷达是倒装的，所以它的角度方向相反，
    而且从后方开始计算。用 180 度减去扫描角度，两个问题一并解决。
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # 归一化到 -180..180 度


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # 在 MAX_DISTANCE 以内找出最近的有效点。
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'最近物体：{closest:.2f} m，角度 {math.degrees(angle):4.0f} 度')
            if abs(angle) > ON_TARGET:
                # 转向它：角度为正向左转，为负向右转。
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # 空的 Twist 表示“停止”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # 由我们自己处理 Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 退出前让车轮停下
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
