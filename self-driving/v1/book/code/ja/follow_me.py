"""ロボットの前でいちばん近い物体に、40 cmの距離を保ってついて行きます。

ロボットソフトウェアのコンテナ内で実行します:  python3 follow_me.py
Ctrl+Cで止めます。
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # メートル: 後ろに保つ距離
SEE_DISTANCE = 1.00    # メートル: これより遠い物は無視する
SEE_ANGLE = math.radians(30)  # 正面から左右に30度ずつ見る
MAX_SPEED = 0.15       # 1秒あたりのメートル
MAX_TURN = 1.0         # 1秒あたりのラジアン


def robot_angle(scan, i):
    """ロボットから見たスキャン点iの角度: 0 = 正面、+ = 左、- = 右。

    ロボットのLiDARは上下逆さまに取り付けてあるので、角度の向きが逆で、
    しかも後ろから始まります。180度からスキャン角度を引くと、両方が直ります。
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180〜180度の範囲に収める


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # ロボットの前方の扇形の範囲で、いちばん近い点を探す。
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'追従中: {closest:.2f} m、方向 {math.degrees(angle):4.0f} 度')
            # 距離を詰めるように走り（近すぎれば下がり）、目標の方へ向きを変える。
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # 何も見えなければ止まる


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+Cは自分で処理する
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 終了する前にホイールを止める
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
