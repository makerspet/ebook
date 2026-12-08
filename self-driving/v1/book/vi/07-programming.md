# 7. Lập trình robot của bạn

Trong chương này, bạn viết và chạy hai chương trình Python ngắn:

- **Quay về phía vật gần nhất.** Robot quay tại chỗ về phía bất kỳ vật nào trong phạm vi 25 cm.
  Chương trình đủ nhỏ để thử ngay trên bàn làm việc.
- **Đi theo tôi.** Robot đi theo vật gần nhất phía trước nó, giữ khoảng cách 40 cm. Hãy đi chậm và
  nó sẽ đi theo bàn chân bạn.

Bạn thử từng chương trình trên mô phỏng trước (chương 6), rồi trên robot thật. Không cần lý thuyết
robot: bạn sao chép code, chạy nó và quan sát robot. Sau mỗi chương trình có một phần giải thích
ngắn.

## Chương trình nói chuyện với robot như thế nào

Phần mềm robot được xây dựng trên ROS 2, nơi các chương trình trao đổi message qua các *topic* có
tên. Chương trình của bạn chỉ dùng hai topic:

- `/scan`: các số đo khoảng cách của LiDAR, một vòng tròn đầy đủ khoảng năm lần mỗi giây.
- `/cmd_vel`: lệnh lái, gồm tốc độ tiến và tốc độ quay. Ứng dụng teleop bằng bàn phím ở chương 3
  cũng gửi lệnh đến đây.

Mỗi chương trình đọc `/scan`, quyết định cách di chuyển và gửi lệnh đến `/cmd_vel`. Cùng một chương
trình chạy được cả trên mô phỏng lẫn trên robot thật.

## Tạo thư mục cho code của bạn

Phần mềm robot chạy trong một Docker container, và mọi thứ bạn lưu bên trong sẽ mất khi container
thoát. Thay vào đó, hãy giữ chương trình trên máy tính và chia sẻ thư mục đó với container.

1. Tạo thư mục `C:\robot_code`.
2. Khởi động container cho mô phỏng như ở chương 6, thêm một tùy chọn `-v` cho thư mục code:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Bên trong container, `C:\robot_code` hiện ra dưới tên `/root/code`.

<div class="page-break"></div>

3. Tải cả hai chương trình vào đó:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/vi/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/vi/follow_me.py
    ```

    Bạn cũng có thể gõ lại chúng từ chương này: lưu từng chương trình vào `C:\robot_code` bằng bất
    kỳ trình soạn thảo văn bản nào, chẳng hạn Notepad, và chọn kiểu file là **All files**.

!!! note "Máy tính Ubuntu"
    Dùng lệnh `docker run` cho Ubuntu ở chương 8, thêm `-v ~/robot_code:/root/code`, và giữ chương
    trình của bạn trong `~/robot_code`.

## Chương trình 1: quay về phía vật gần nhất

### Thử trên mô phỏng

1. Trong terminal container thứ nhất, khởi động thế giới mô phỏng:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Trong terminal container thứ hai, đặt quả bóng đỏ cách robot 30 cm về bên phải:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Robot bắt đầu tại `x = -2.0`, `y = -0.5`, quay mặt theo trục `x`. Luôn đặt đồ vật sao cho
    chúng không chồng lên robot; quả bóng được tạo ngay trên robot sẽ hất văng nó đi.

3. Chạy chương trình:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Quan sát robot quay sang phải cho đến khi hướng về phía quả bóng. Terminal hiển thị những gì
   robot thấy, với `0` nghĩa là thẳng phía trước:

    ```
    gần nhất: 0.17 m ở góc   -1 độ
    ```

5. Trong cửa sổ Gazebo, nhấn **T** (chế độ dịch chuyển), kéo quả bóng đến một chỗ khác gần robot
   và xem robot quay lại. Mọi thứ cách xa hơn 25 cm đều bị bỏ qua.
6. Nhấn **Ctrl+C** để dừng chương trình. Chương trình dừng bánh xe trước khi thoát.

### Chương trình

```python
"""Quay tại chỗ để hướng về phía vật gần nhất trong phạm vi 25 cm.

Chạy bên trong container của phần mềm robot:  python3 face_closest.py
Dừng bằng Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # mét: bỏ qua mọi thứ ở xa hơn
TURN_SPEED = 1.0     # radian mỗi giây, tối đa
ON_TARGET = math.radians(5)  # đủ gần: ngừng quay


def robot_angle(scan, i):
    """Góc của điểm quét i theo hướng nhìn của robot: 0 = thẳng phía trước, + = trái, - = phải.

    LiDAR của robot được lắp úp ngược, nên các góc của nó chạy theo chiều ngược lại,
    bắt đầu từ phía sau. Lấy 180 độ trừ góc quét sẽ sửa được cả hai.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # đưa về khoảng -180..180 độ


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Tìm điểm hợp lệ gần nhất trong phạm vi MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'gần nhất: {closest:.2f} m ở góc {math.degrees(angle):4.0f} độ')
            if abs(angle) > ON_TARGET:
                # Quay về phía nó: sang trái nếu góc dương, sang phải nếu góc âm.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # Twist rỗng nghĩa là “dừng”


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # tự xử lý Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # dừng bánh xe trước khi thoát
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Cách hoạt động

- `on_scan` chạy mỗi khi có một lần quét LiDAR mới trên `/scan`.
- Vòng lặp duyệt qua tất cả số đo khoảng cách và giữ lại số đo gần nhất dưới 25 cm.
- `robot_angle` chuyển vị trí của số đo trong lần quét thành một góc quanh robot: `0` là thẳng
  phía trước, dương là bên trái, âm là bên phải.
- Nếu vật lệch hơn 5 độ, robot quay về phía nó. Tốc độ quay tăng theo góc lệch, nên robot chậm dần
  khi đã gần thẳng hàng. `twist.angular.z` là tốc độ quay.
- Gửi một `Twist` rỗng đến `/cmd_vel` sẽ dừng robot.

### Thử trên robot

1. Chạy thử robot như ở chương 3, khởi động container có thêm thư mục code:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Sau đó chạy `ros2 launch kaiaai_bringup physical.launch.py` và bật robot.

2. Đặt robot trên bàn làm việc, cách xa tường và các đồ vật khác.
3. Trong terminal container thứ hai, chạy `python3 /root/code/face_closest.py`.
4. Đưa tay hoặc một vật nhỏ, chẳng hạn một chiếc cốc, cách robot khoảng 15–20 cm và di chuyển nó
   xung quanh. Robot quay về phía vật đó. Với chiếc cốc đặt phía trước bên trái robot, kết quả in
   ra như sau:

    ```
    gần nhất: 0.14 m ở góc   52 độ
    gần nhất: 0.14 m ở góc   52 độ
    ...
    gần nhất: 0.14 m ở góc   -2 độ
    ```

    Ban đầu chiếc cốc lệch 52 độ về bên trái; khi robot đã hướng về phía nó, góc giảm xuống khoảng 0
    và robot dừng lại.

    ![Robot đã quay về phía chiếc cốc. Máy tính xách tay hiển thị dữ liệu quét LiDAR trực tiếp trong RViz.](frames/robot_faces_cup.jpg)



!!! tip "Phía nào là phía trước?"
    Trước khi tin vào chuyển động của robot, hãy kiểm tra kết quả in ra: đặt một vật ngay trước
    robot thì phải đọc được khoảng `0 độ`; bên trái robot, khoảng `90`; bên phải, khoảng `-90`.

## Chương trình 2: đi theo tôi

### Thử trên mô phỏng

1. Khởi động lại mô phỏng (`Ctrl+C` rồi chạy lại `world.launch.py`) để robot trở về vị trí xuất
   phát, quay mặt theo trục `x`.
2. Đặt quả bóng cách phía trước robot 70 cm:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Chạy chương trình:

    ```
    python3 /root/code/follow_me.py
    ```

4. Robot chạy về phía quả bóng và dừng cách nó khoảng 40 cm:

    ```
    đang theo: 0.40 m ở góc    3 độ
    ```

5. Trong Gazebo, kéo quả bóng (**T**) ra xa hơn một chút hoặc sang một bên. Robot đi theo. Kéo
   bóng lại gần thì robot lùi lại.
6. Nhấn **Ctrl+C** để dừng.

### Chương trình

```python
"""Đi theo vật gần nhất phía trước robot, giữ khoảng cách 40 cm.

Chạy bên trong container của phần mềm robot:  python3 follow_me.py
Dừng bằng Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # mét: khoảng cách giữ ở phía sau
SEE_DISTANCE = 1.00    # mét: bỏ qua mọi thứ ở xa hơn
SEE_ANGLE = math.radians(30)  # nhìn 30 độ về mỗi bên so với hướng thẳng phía trước
MAX_SPEED = 0.15       # mét mỗi giây
MAX_TURN = 1.0         # radian mỗi giây


def robot_angle(scan, i):
    """Góc của điểm quét i theo hướng nhìn của robot: 0 = thẳng phía trước, + = trái, - = phải.

    LiDAR của robot được lắp úp ngược, nên các góc của nó chạy theo chiều ngược lại,
    bắt đầu từ phía sau. Lấy 180 độ trừ góc quét sẽ sửa được cả hai.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # đưa về khoảng -180..180 độ


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Tìm điểm gần nhất trong vùng hình nón phía trước robot.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'đang theo: {closest:.2f} m ở góc {math.degrees(angle):4.0f} độ')
            # Chạy để thu hẹp khoảng cách (lùi lại nếu quá gần) và lái về phía mục tiêu.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # không thấy gì: dừng


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # tự xử lý Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # dừng bánh xe trước khi thoát
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Cách hoạt động

- Robot chỉ nhìn trong một vùng hình nón 60 độ ngay phía trước (`SEE_ANGLE`, 30 độ về mỗi bên) và
  xa tối đa 1 m (`SEE_DISTANCE`). Vật nào gần nhất trong vùng đó là vật robot đi theo.
- Tốc độ tiến phụ thuộc vào khoảng cách: quá xa thì tiến lên; quá gần thì lùi lại; ở 40 cm
  (`KEEP_DISTANCE`) thì đứng yên. `twist.linear.x` là tốc độ tiến.
- Tốc độ quay lái robot về phía vật, như ở chương trình 1.
- Nếu không có gì trong vùng hình nón, robot dừng lại.

### Thử trên robot

1. Chạy thử robot như ở chương trình 1 và đặt nó xuống sàn ở chỗ thoáng.
2. Đứng cách phía trước robot khoảng 60 cm và chạy `python3 /root/code/follow_me.py`.
3. Lùi lại từ từ. Robot đi theo bàn chân bạn. Bước về phía robot thì nó lùi lại.
   Đây là kết quả in ra khi tôi đặt chân trước robot và di chuyển chân xung quanh:

    ```
    đang theo: 0.66 m ở góc   25 độ
    đang theo: 0.55 m ở góc   -2 độ
    đang theo: 0.57 m ở góc   30 độ
    đang theo: 0.37 m ở góc   -4 độ
    đang theo: 0.29 m ở góc    0 độ
    ```

    ![Robot đi theo bàn chân tôi.](frames/robot_follows_foot.jpg)

4. Nhấn **Ctrl+C** để dừng.

!!! warning
    Dọn trống khu vực, bắt đầu chậm và luôn để tay sẵn ở **Ctrl+C**. Robot đi theo bất cứ thứ gì gần
    nhất phía trước nó, có thể là chân ghế chứ không phải bạn.

## Biến chương trình thành của bạn

Mọi thiết lập đều là một giá trị có tên ở đầu mỗi chương trình. Thay đổi một giá trị, lưu file và
chạy lại chương trình:

- **Quay về phía vật gần nhất:** đặt `MAX_DISTANCE = 0.5` để phản ứng với vật ở xa đến 50 cm.
- **Đi theo tôi:** đặt `KEEP_DISTANCE = 0.6` để giữ khoảng cách xa hơn, hoặc
  `SEE_ANGLE = math.radians(15)` để có góc nhìn hẹp hơn, ít bị bắt nhầm chân ghế hơn.
- **Tốc độ:** giảm `TURN_SPEED`, `MAX_SPEED` hoặc `MAX_TURN` để robot chuyển động nhẹ nhàng hơn.

Giữ `MAX_SPEED` thấp hơn hẳn tốc độ tối đa của robot, khoảng 0.4 m/s.

## Để trợ lý AI điều khiển robot

Một trợ lý lập trình AI có thể chạy lệnh trên máy tính của bạn, chẳng hạn Claude Code, có thể điều
khiển robot qua chính container đó: xem dữ liệu quét LiDAR, chạy các chương trình của bạn và gửi
lệnh lái, tất cả từ những yêu cầu bằng ngôn ngữ thông thường. Các chương trình trong chương này đã
được thử trên robot thật theo cách đó.

1. Cài một trợ lý lập trình AI có thể chạy lệnh terminal trên máy tính của bạn.
2. Chạy thử robot như ở chương 3, để container `makerspet` đang chạy và robot đã kết nối.
3. Trong tin nhắn đầu tiên, cung cấp cho trợ lý những thông tin nó cần và các quy tắc an toàn của
   bạn:

    ```
    Phần mềm robot của tôi chạy trong một Docker container tên là makerspet, và robot đã kết nối.
    Chạy lệnh trong đó bằng: docker exec makerspet bash -lc "<lệnh>"
    Dữ liệu quét LiDAR ở topic /scan; lệnh lái gửi đến /cmd_vel (geometry_msgs/Twist).
    Góc quét bị lật ngược: góc quanh robot bằng 180 độ trừ góc quét.
    Quy tắc: quan sát trước khi di chuyển, giữ tốc độ dưới 0.15 m/s, giới hạn mỗi chuyển động trong 15 giây,
    và luôn kết thúc bằng cách gửi một Twist bằng 0 đến /cmd_vel.
    Trước tiên, hãy cho tôi biết robot thấy gì trong phạm vi 50 cm.
    ```

4. Sau đó yêu cầu điều bạn muốn, ví dụ:
    - “Tôi đặt một chiếc cốc cạnh robot. Nó ở đâu?”
    - “Sao chép face_closest.py vào container và chạy nó trong 15 giây.”
    - “Tôi đặt chân trước robot. Cho robot đi theo chân tôi trong 10 giây.”

!!! warning
    Trợ lý AI có thể mắc lỗi. Xem kỹ từng lệnh trước khi chấp thuận, giữ robot trên sàn và tránh xa
    các mép cao, và luôn để tay sẵn ở công tắc nguồn.
