"""その場で回転して、25 cm以内でいちばん近い物体の方を向きます。

ロボットソフトウェアのコンテナ内で実行します:  python3 face_closest.py
Ctrl+Cで止めます。
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # メートル: これより遠い物は無視する
TURN_SPEED = 1.0     # 1秒あたりのラジアン（最大値）
ON_TARGET = math.radians(5)  # これだけ近ければ十分: 回転をやめる


def robot_angle(scan, i):
    """ロボットから見たスキャン点iの角度: 0 = 正面、+ = 左、- = 右。

    ロボットのLiDARは上下逆さまに取り付けてあるので、角度の向きが逆で、
    しかも後ろから始まります。180度からスキャン角度を引くと、両方が直ります。
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180〜180度の範囲に収める


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # MAX_DISTANCE以内で、いちばん近い有効な点を探す。
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'いちばん近い物体: {closest:.2f} m、方向 {math.degrees(angle):4.0f} 度')
            if abs(angle) > ON_TARGET:
                # その方へ回転する: 角度がプラスなら左、マイナスなら右。
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # 空のTwistは「止まれ」の意味


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+Cは自分で処理する
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 終了する前にホイールを止める
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
