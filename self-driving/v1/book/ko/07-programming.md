# 7. 로봇 프로그래밍하기

이 장에서는 짧은 Python 프로그램 2개를 작성하고 실행해요.

- **가장 가까운 물체 바라보기.** 로봇이 25 cm 안에 있는 물체 쪽으로 제자리에서 회전해요. 책상
  위에서 해 볼 수 있을 만큼 작은 프로그램이에요.
- **따라오기.** 로봇이 앞에 있는 가장 가까운 물체를 40 cm 거리를 두고 따라가요. 천천히 걸으면
  로봇이 발을 따라와요.

각 프로그램은 먼저 시뮬레이션(6장)에서 해 보고, 그다음 실제 로봇에서 실행해요. 로봇 공학 이론은
필요 없어요. 코드를 복사해 실행하고 로봇을 지켜보면 돼요. 프로그램마다 짧은 설명이 이어져요.

## 로봇 프로그램이 로봇과 통신하는 방법

로봇 소프트웨어는 ROS 2를 기반으로 해요. ROS 2에서는 프로그램들이 이름이 붙은 *토픽*으로 메시지를
주고받아요. 여러분의 프로그램은 두 가지만 사용해요.

- `/scan`: LiDAR의 거리 측정값이에요. 1초에 약 다섯 번, 한 바퀴씩 들어와요.
- `/cmd_vel`: 주행 명령이에요. 전진 속도와 회전 속도로 이루어져요. 3장의 키보드 텔레옵 앱도 이곳으로
  명령을 보내요.

각 프로그램은 `/scan`을 읽고, 어떻게 움직일지 정한 다음, `/cmd_vel`로 명령을 보내요. 같은
프로그램이 시뮬레이션과 실제 로봇에서 모두 동작해요.

## 코드용 폴더 준비하기

로봇 소프트웨어는 Docker 컨테이너에서 실행되고, 컨테이너 안에 저장한 것은 컨테이너가 종료되면 모두
사라져요. 그래서 프로그램은 PC에 두고 그 폴더를 컨테이너와 공유하세요.

1. `C:\robot_code` 폴더를 만드세요.
2. 6장에서처럼 시뮬레이션용 컨테이너를 시작하되, 코드 폴더용 `-v` 옵션을 하나 더 붙이세요.

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    컨테이너 안에서는 `C:\robot_code`가 `/root/code`로 보여요.

<div class="page-break"></div>

3. 두 프로그램을 이 폴더에 내려받으세요.

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ko/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ko/follow_me.py
    ```

    이 장을 보고 직접 입력해도 돼요. 메모장(Notepad) 같은 텍스트 편집기로 각 프로그램을
    `C:\robot_code`에 저장하되, 파일 형식은 **All files**를 고르세요.

!!! note "Ubuntu PC"
    8장의 Ubuntu용 `docker run` 명령에 `-v ~/robot_code:/root/code`를 추가해 사용하고, 프로그램은
    `~/robot_code`에 두세요.

## 프로그램 1: 가장 가까운 물체 바라보기

### 시뮬레이션에서 해 보기

1. 첫 번째 컨테이너 터미널에서 가상 세계를 시작하세요.

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. 두 번째 컨테이너 터미널에서 빨간 공을 로봇 오른쪽 30 cm 위치에 놓으세요.

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    로봇은 `x = -2.0`, `y = -0.5`에서 `x` 방향을 바라보며 시작해요. 물체는 항상 로봇과 겹치지 않게
    놓으세요. 로봇 위에 공을 생성하면 로봇이 튕겨 나가요.

3. 프로그램을 실행하세요.

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. 로봇이 공을 바라볼 때까지 오른쪽으로 회전하는 모습을 지켜보세요. 터미널에 로봇이 보는 것이
   표시돼요. `0`은 정면이라는 뜻이에요.

    ```
    가장 가까운 물체: 0.17 m, 각도   -1도
    ```

5. Gazebo 창에서 **T**(이동 모드)를 누르고 공을 로봇 근처의 다른 곳으로 드래그한 다음, 로봇이 다시
   회전하는 모습을 지켜보세요. 25 cm보다 멀리 있는 것은 무시해요.
6. **Ctrl+C**를 눌러 프로그램을 멈추세요. 프로그램은 종료하기 전에 바퀴를 멈춰요.

### 프로그램

```python
"""25 cm 안에서 가장 가까운 물체를 향해 제자리에서 회전해요.

로봇 소프트웨어의 컨테이너 안에서 실행하세요:  python3 face_closest.py
Ctrl+C로 멈춰요.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # 미터: 이보다 먼 것은 무시
TURN_SPEED = 1.0     # 초당 라디안, 최대값
ON_TARGET = math.radians(5)  # 이 정도면 충분히 가까움: 회전 멈춤


def robot_angle(scan, i):
    """로봇이 보는 스캔 점 i의 각도: 0 = 정면, + = 왼쪽, - = 오른쪽.

    로봇의 LiDAR는 거꾸로 장착돼 있어서 각도가 반대 방향으로 돌고,
    뒤쪽에서 시작해요. 180도에서 스캔 각도를 빼면 둘 다 바로잡혀요.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180도 범위로 맞춤


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # MAX_DISTANCE 안에서 가장 가까운 유효한 점을 찾아요.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'가장 가까운 물체: {closest:.2f} m, 각도 {math.degrees(angle):4.0f}도')
            if abs(angle) > ON_TARGET:
                # 물체 쪽으로 회전해요. 각도가 양수면 왼쪽, 음수면 오른쪽이에요.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # 빈 Twist는 “정지”라는 뜻


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C는 직접 처리
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 종료하기 전에 바퀴를 멈춤
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### 동작 원리

- `on_scan`은 `/scan`에 새 LiDAR 스캔이 들어올 때마다 실행돼요.
- 반복문은 모든 거리 측정값을 살펴보고 25 cm 미만에서 가장 가까운 값을 남겨요.
- `robot_angle`은 스캔 안에서 측정값의 위치를 로봇 기준 각도로 바꿔요. `0`은 정면, 양수는 왼쪽,
  음수는 오른쪽이에요.
- 물체가 5도보다 많이 벗어나 있으면 로봇이 그쪽으로 회전해요. 회전 속도는 각도에 따라 커지므로,
  방향이 맞아 갈수록 느려져요. `twist.angular.z`가 회전 속도예요.
- `/cmd_vel`에 빈 `Twist`를 발행하면 로봇이 멈춰요.

### 로봇에서 해 보기

1. 3장에서처럼 로봇을 브링업하되, 코드 폴더를 추가해 컨테이너를 시작하세요.

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    그런 다음 `ros2 launch kaiaai_bringup physical.launch.py`를 실행하고 로봇의 전원을 켜세요.

2. 벽이나 다른 물체에서 떨어진 곳에 로봇을 책상 위에 놓으세요.
3. 두 번째 컨테이너 터미널에서 `python3 /root/code/face_closest.py`를 실행하세요.
4. 손이나 컵 같은 작은 물체를 로봇에서 15–20 cm 정도 떨어진 곳에 대고 이리저리 움직여 보세요.
   로봇이 그 물체 쪽으로 회전해요. 컵을 로봇의 왼쪽 앞에 두면 출력은 다음과 같아요.

    ```
    가장 가까운 물체: 0.14 m, 각도   52도
    가장 가까운 물체: 0.14 m, 각도   52도
    ...
    가장 가까운 물체: 0.14 m, 각도   -2도
    ```

    컵은 처음에 왼쪽 52도에 있어요. 로봇이 컵을 바라보면 각도가 0 근처로 떨어지고 로봇이 멈춰요.

    ![로봇이 컵 쪽으로 회전했어요. 노트북에는 RViz의 실시간 LiDAR 스캔이 보여요.](frames/robot_faces_cup.jpg)



!!! tip "어느 쪽이 앞일까요?"
    로봇의 움직임을 믿기 전에 출력을 확인하세요. 로봇 앞에 물체를 대면 약 `0도`, 왼쪽에 대면 약
    `90`, 오른쪽에 대면 약 `-90`이 나와야 해요.

## 프로그램 2: 따라오기

### 시뮬레이션에서 해 보기

1. 시뮬레이션을 새로 시작하세요(`Ctrl+C`를 누르고 `world.launch.py`를 다시 실행). 그러면 로봇이
   `x` 방향을 바라보며 출발 위치로 돌아와요.
2. 공을 로봇 앞 70 cm 위치에 놓으세요.

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. 프로그램을 실행하세요.

    ```
    python3 /root/code/follow_me.py
    ```

4. 로봇이 공 쪽으로 주행하다가 공에서 40 cm 정도 떨어진 곳에서 멈춰요.

    ```
    따라가는 중: 0.40 m, 각도    3도
    ```

5. Gazebo에서 공을 (**T**로) 조금 더 멀리 또는 옆으로 드래그하세요. 로봇이 따라가요. 더 가까이
   드래그하면 로봇이 후진해요.
6. **Ctrl+C**를 눌러 멈추세요.

### 프로그램

```python
"""로봇 앞에서 가장 가까운 물체를 40 cm 거리를 두고 따라가요.

로봇 소프트웨어의 컨테이너 안에서 실행하세요:  python3 follow_me.py
Ctrl+C로 멈춰요.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # 미터: 뒤에서 유지할 거리
SEE_DISTANCE = 1.00    # 미터: 이보다 먼 것은 무시
SEE_ANGLE = math.radians(30)  # 정면에서 양쪽으로 30도씩 봄
MAX_SPEED = 0.15       # 초당 미터
MAX_TURN = 1.0         # 초당 라디안


def robot_angle(scan, i):
    """로봇이 보는 스캔 점 i의 각도: 0 = 정면, + = 왼쪽, - = 오른쪽.

    로봇의 LiDAR는 거꾸로 장착돼 있어서 각도가 반대 방향으로 돌고,
    뒤쪽에서 시작해요. 180도에서 스캔 각도를 빼면 둘 다 바로잡혀요.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180도 범위로 맞춤


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # 로봇 앞의 원뿔 범위에서 가장 가까운 점을 찾아요.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'따라가는 중: {closest:.2f} m, 각도 {math.degrees(angle):4.0f}도')
            # 거리를 좁히도록 주행하고(너무 가까우면 후진) 목표 쪽으로 방향을 틀어요.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # 보이는 것이 없으면 정지


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C는 직접 처리
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 종료하기 전에 바퀴를 멈춤
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### 동작 원리

- 로봇은 정면의 60도 원뿔 범위(`SEE_ANGLE`, 양쪽으로 30도씩)에서 1 m 거리(`SEE_DISTANCE`)까지만
  봐요. 그 범위 안에서 가장 가까운 것을 따라가요.
- 전진 속도는 거리 차이에 따라 달라져요. 너무 멀면 전진하고, 너무 가까우면 후진하고, 40 cm
  (`KEEP_DISTANCE`)에서는 멈춰 있어요. `twist.linear.x`가 전진 속도예요.
- 회전 속도는 프로그램 1처럼 물체 쪽으로 방향을 틀어요.
- 원뿔 범위 안에 아무것도 없으면 로봇이 멈춰요.

### 로봇에서 해 보기

1. 프로그램 1에서처럼 로봇을 브링업하고 넓은 곳의 바닥에 놓으세요.
2. 로봇 앞 60 cm 정도에 서서 `python3 /root/code/follow_me.py`를 실행하세요.
3. 천천히 뒤로 물러나세요. 로봇이 발을 따라와요. 로봇 쪽으로 다가가면 로봇이 후진해요.
   다음은 로봇 앞에 제 발을 두고 이리저리 움직였을 때의 출력이에요.

    ```
    따라가는 중: 0.66 m, 각도   25도
    따라가는 중: 0.55 m, 각도   -2도
    따라가는 중: 0.57 m, 각도   30도
    따라가는 중: 0.37 m, 각도   -4도
    따라가는 중: 0.29 m, 각도    0도
    ```

    ![제 발을 따라오는 로봇.](frames/robot_follows_foot.jpg)

4. **Ctrl+C**를 눌러 멈추세요.

!!! warning
    주변을 치우고, 천천히 시작하고, **Ctrl+C**를 바로 누를 수 있게 준비하세요. 로봇은 앞에서 가장
    가까운 것을 따라가는데, 그게 여러분이 아니라 의자 다리일 수도 있어요.

## 나만의 프로그램으로 바꾸기

모든 설정은 각 프로그램 맨 위에 이름이 붙은 값으로 있어요. 하나를 바꾸고 파일을 저장한 다음
프로그램을 다시 실행하세요.

- **가장 가까운 물체 바라보기:** `MAX_DISTANCE = 0.5`로 설정하면 50 cm 안의 물체에 반응해요.
- **따라오기:** `KEEP_DISTANCE = 0.6`으로 설정하면 더 멀리 떨어져 따라오고,
  `SEE_ANGLE = math.radians(15)`로 설정하면 시야가 좁아져 의자 다리를 잡을 가능성이 줄어요.
- **속도:** `TURN_SPEED`, `MAX_SPEED`, `MAX_TURN`을 낮추면 더 부드럽게 움직여요.

`MAX_SPEED`는 로봇의 최고 속도인 약 0.4 m/s보다 훨씬 낮게 유지하세요.

## AI 어시스턴트에게 로봇 운전 맡기기

Claude Code처럼 PC에서 명령을 실행할 수 있는 AI 코딩 어시스턴트는 같은 컨테이너를 통해 로봇을
제어할 수 있어요. LiDAR 스캔을 살펴보고, 여러분의 프로그램을 실행하고, 주행 명령을 보내는 일을 모두
평범한 말로 요청하면 돼요. 이 장의 프로그램도 이렇게 실제 로봇에서 테스트했어요.

1. PC에서 터미널 명령을 실행할 수 있는 AI 코딩 어시스턴트를 설치하세요.
2. 3장에서처럼 로봇을 브링업해서 `makerspet` 컨테이너가 실행 중이고 로봇이 연결된 상태로 만드세요.
3. 첫 메시지에서 어시스턴트에게 필요한 정보와 안전 규칙을 알려 주세요.

    ```
    제 로봇의 소프트웨어는 makerspet이라는 Docker 컨테이너에서 실행 중이고, 로봇은 연결돼 있어요.
    컨테이너 안에서 명령을 실행하려면: docker exec makerspet bash -lc "<명령>"
    LiDAR 스캔은 /scan에 있고, 주행 명령은 /cmd_vel(geometry_msgs/Twist)로 보내요.
    스캔 각도는 좌우가 뒤집혀 있어요: 로봇 기준 각도는 180도에서 스캔 각도를 뺀 값이에요.
    규칙: 움직이기 전에 먼저 살펴보고, 속도는 0.15 m/s 미만으로, 모든 동작은 15초 이내로 제한하고,
    항상 /cmd_vel에 0인 Twist를 발행해서 마무리하세요.
    먼저, 로봇이 50 cm 안에서 무엇을 보는지 알려 주세요.
    ```

4. 그런 다음 원하는 것을 요청하세요. 예를 들면 다음과 같아요.
    - “로봇 옆에 컵을 놓았어요. 컵이 어디 있나요?”
    - “face_closest.py를 컨테이너에 복사해서 15초 동안 실행해 주세요.”
    - “로봇 앞에 제 발을 두었어요. 10초 동안 로봇이 제 발을 따라오게 해 주세요.”

!!! warning
    AI 어시스턴트도 실수를 해요. 명령을 승인하기 전에 하나하나 검토하고, 로봇은 바닥에서 가장자리와
    떨어진 곳에 두고, 전원 스위치 가까이에 손을 두세요.
