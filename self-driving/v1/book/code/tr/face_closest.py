"""Yerinde dönerek 25 cm içindeki en yakın nesneye yönelir.

Robot yazılımının konteynerinde çalıştırın:  python3 face_closest.py
Ctrl+C ile durdurun.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metre: bundan uzaktaki her şeyi yok say
TURN_SPEED = 1.0     # saniyede radyan, en fazla
ON_TARGET = math.radians(5)  # yeterince yakın: dönmeyi bırak


def robot_angle(scan, i):
    """Tarama noktası i'nin robottan görülen açısı: 0 = tam karşı, + = sol, - = sağ.

    Robotun LiDAR'ı ters monte edilmiştir; bu yüzden açıları ters yönde ilerler ve
    arkadan başlar. 180 dereceden tarama açısını çıkarmak ikisini birden düzeltir.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 derece aralığına sar


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # MAX_DISTANCE içindeki en yakın geçerli noktayı bul.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'en yakın: {closest:.2f} m, açı {math.degrees(angle):4.0f} derece')
            if abs(angle) > ON_TARGET:
                # Ona doğru dön: pozitif açılarda sola, negatif açılarda sağa.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # boş bir Twist "dur" demektir


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C'yi kendimiz yakalıyoruz
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # çıkmadan önce tekerlekleri durdur
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
