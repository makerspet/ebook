"""Robotun önündeki en yakın nesneyi 40 cm mesafeyi koruyarak takip eder.

Robot yazılımının konteynerinde çalıştırın:  python3 follow_me.py
Ctrl+C ile durdurun.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metre: ne kadar geride kalınacak
SEE_DISTANCE = 1.00    # metre: bundan uzaktaki her şeyi yok say
SEE_ANGLE = math.radians(30)  # tam karşının her iki yanına 30 derece bak
MAX_SPEED = 0.15       # saniyede metre
MAX_TURN = 1.0         # saniyede radyan


def robot_angle(scan, i):
    """Tarama noktası i'nin robottan görülen açısı: 0 = tam karşı, + = sol, - = sağ.

    Robotun LiDAR'ı ters monte edilmiştir; bu yüzden açıları ters yönde ilerler ve
    arkadan başlar. 180 dereceden tarama açısını çıkarmak ikisini birden düzeltir.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 derece aralığına sar


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Robotun önündeki konide en yakın noktayı bul.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'takip: {closest:.2f} m, açı {math.degrees(angle):4.0f} derece')
            # Aradaki mesafeyi kapatmak için ilerle (çok yakınsa geri git) ve hedefe doğru dön.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # görünürde bir şey yok: dur


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C'yi kendimiz yakalıyoruz
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # çıkmadan önce tekerlekleri durdur
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
