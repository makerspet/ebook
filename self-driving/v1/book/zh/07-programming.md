# 7. 给机器人编程

本章中，你将编写并运行两个简短的 Python 程序：

- **转向最近的物体。**机器人原地转向 25 cm 以内的任何物体。程序很小，可以在桌面上试。
- **跟随我。**机器人跟随它前方最近的物体，保持 40 cm 的距离。慢慢走，它会跟着你的脚。

每个程序先在仿真中试（第 6 章），再在真机器人上试。不需要任何机器人理论：复制代码，运行，看机器人动起来就行。每个程序后面都有简短的说明。

## 机器人程序如何与机器人通信

机器人软件基于 ROS 2，程序之间通过有名字的*话题*交换消息。你的程序只用到两个：

- `/scan`：激光雷达的距离读数，每秒约五圈完整扫描。
- `/cmd_vel`：行驶指令，包括前进速度和转向速度。第 3 章中的键盘遥控程序也把指令发到这里。

每个程序读取 `/scan`，决定怎么动，然后向 `/cmd_vel` 发送指令。同一个程序既能在仿真中运行，也能在真机器人上运行。

## 为代码准备一个文件夹

机器人软件运行在 Docker 容器中，容器退出时，你在里面保存的一切都会丢失。所以把程序保存在电脑上，再把文件夹共享给容器。

1. 创建文件夹 `C:\robot_code`。
2. 按第 6 章启动仿真用的容器，并为代码文件夹多加一个 `-v` 选项：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    在容器中，`C:\robot_code` 显示为 `/root/code`。

<div class="page-break"></div>

3. 把两个程序下载到这个文件夹：

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/zh/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/zh/follow_me.py
    ```

    你也可以照着本章把它们敲进去：用任意文本编辑器（例如记事本）把每个程序保存到 `C:\robot_code`，文件类型选 **All files**。

!!! note "Ubuntu 电脑"
    使用第 8 章中 Ubuntu 的 `docker run` 命令，加上 `-v ~/robot_code:/root/code`，并把程序保存在 `~/robot_code` 中。

## 程序 1：转向最近的物体

### 在仿真中试一试

1. 在第一个容器终端中启动仿真世界：

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. 在第二个容器终端中，把红球放在机器人右侧 30 cm 处：

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    机器人的起点是 `x = -2.0`、`y = -0.5`，朝向 `x` 方向。放置物体时一定不要与机器人重叠；生成在机器人身上的球会把机器人撞开。

3. 运行程序：

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. 看着机器人向右转，直到面对球。终端显示机器人看到的情况，`0` 表示正前方：

    ```
    最近物体：0.17 m，角度   -1 度
    ```

5. 在 Gazebo 窗口中按 **T**（平移模式），把球拖到机器人附近的另一个位置，看它再次转向。25 cm 以外的东西都会被忽略。
6. 按 **Ctrl+C** 停止程序。程序退出前会让车轮停下。

### 程序

```python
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
```

### 工作原理

- 每当 `/scan` 上收到一帧新的激光雷达扫描，`on_scan` 就运行一次。
- 循环遍历所有距离读数，保留 25 cm 以内最近的那个。
- `robot_angle` 把读数在扫描中的位置换算成机器人周围的角度：`0` 是正前方，正值在左，负值在右。
- 如果物体偏离超过 5 度，机器人就转向它。转向速度随角度增大，所以快对准时会慢下来。`twist.angular.z` 就是转向速度。
- 向 `/cmd_vel` 发布一个空的 `Twist`，机器人就会停下。

### 在机器人上试一试

1. 按第 3 章完成机器人上电调试，启动容器时加上代码文件夹：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    然后运行 `ros2 launch kaiaai_bringup physical.launch.py`，打开机器人电源。

2. 把机器人放在桌上，远离墙壁和其他物体。
3. 在第二个容器终端中运行 `python3 /root/code/face_closest.py`。
4. 把手或一个小物体（例如杯子）放在离机器人约 15–20 cm 处，来回移动。机器人会转过去面对它。杯子放在机器人左前方时，输出是这样的：

    ```
    最近物体：0.14 m，角度   52 度
    最近物体：0.14 m，角度   52 度
    ...
    最近物体：0.14 m，角度   -2 度
    ```

    杯子起初在左侧 52 度；机器人转过去面对它之后，角度降到 0 左右，机器人停下。

    ![机器人已转过去面对杯子。笔记本电脑上的 RViz 显示实时的激光雷达扫描。](frames/robot_faces_cup.jpg)



!!! tip "哪边是前方？"
    在信任机器人的动作之前，先检查打印输出：把物体放在机器人正前方，应显示约 `0 度`；放在左边，约 `90`；放在右边，约 `-90`。

## 程序 2：跟随我

### 在仿真中试一试

1. 重新开始一次仿真（按 `Ctrl+C`，再重新启动 `world.launch.py`），让机器人回到起点，朝向 `x` 方向。
2. 把球放在机器人前方 70 cm 处：

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. 运行程序：

    ```
    python3 /root/code/follow_me.py
    ```

4. 机器人朝球开过去，在离球约 40 cm 处停下：

    ```
    跟随：0.40 m，角度    3 度
    ```

5. 在 Gazebo 中把球（按 **T**）拖远一点或拖到侧面。机器人会跟上。把球拖近，机器人就后退。
6. 按 **Ctrl+C** 停止。

### 程序

```python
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
```

### 工作原理

- 机器人只看正前方 60 度的扇形范围（`SEE_ANGLE`，左右各 30 度），最远 1 m（`SEE_DISTANCE`）。它跟随的就是这个扇形范围里最近的东西。
- 前进速度取决于距离：太远就前进；太近就后退；在 40 cm（`KEEP_DISTANCE`）处停住不动。`twist.linear.x` 就是前进速度。
- 和程序 1 一样，转向速度让机器人转向物体。
- 如果扇形范围里什么都没有，机器人就停下。

### 在机器人上试一试

1. 像程序 1 那样启动机器人，把它放在地上空旷的地方。
2. 站在它前方约 60 cm 处，运行 `python3 /root/code/follow_me.py`。
3. 慢慢后退。机器人会跟着你的脚。朝它走过去，它就后退。下面是我把脚放在机器人前方、来回移动时的输出：

    ```
    跟随：0.66 m，角度   25 度
    跟随：0.55 m，角度   -2 度
    跟随：0.57 m，角度   30 度
    跟随：0.37 m，角度   -4 度
    跟随：0.29 m，角度    0 度
    ```

    ![机器人跟随我的脚。](frames/robot_follows_foot.jpg)

4. 按 **Ctrl+C** 停止。

!!! warning
    清空周围区域，开始时慢一点，手放在 **Ctrl+C** 附近。机器人跟随的是它前方最近的东西，那可能是椅子腿而不是你。

## 改成你自己的

每个程序的所有设置都是程序开头的具名常量。改一个，保存文件，再运行一次程序：

- **转向最近的物体：**设置 `MAX_DISTANCE = 0.5`，让它对 50 cm 以内的物体作出反应。
- **跟随我：**设置 `KEEP_DISTANCE = 0.6`，跟得更远一些；或设置 `SEE_ANGLE = math.radians(15)`，视野更窄，不容易把椅子腿当成目标。
- **速度：**调低 `TURN_SPEED`、`MAX_SPEED` 或 `MAX_TURN`，动作会更平缓。

让 `MAX_SPEED` 远低于机器人约 0.4 m/s 的最高速度。

## 让 AI 助手来驾驶机器人

能在你电脑上运行命令的 AI 编程助手（例如 Claude Code）可以通过同一个容器控制机器人：查看激光雷达扫描、运行你的程序、发送行驶指令，全部只需用日常语言提出请求。本章的程序就是这样在真机器人上测试的。

1. 安装一个能在你电脑上运行终端命令的 AI 编程助手。
2. 按第 3 章完成机器人上电调试，让 `makerspet` 容器保持运行，机器人保持连接。
3. 在第一条消息中，告诉助手它需要知道的情况和你的安全规则：

    ```
    我的机器人软件运行在名为 makerspet 的 Docker 容器中，机器人已连接。
    在容器中运行命令的方法：docker exec makerspet bash -lc "<命令>"
    激光雷达扫描在 /scan 上；行驶指令发到 /cmd_vel（geometry_msgs/Twist）。
    扫描角度是镜像的：机器人周围的角度 = 180 度减去扫描角度。
    规则：先看再动，速度保持在 0.15 m/s 以下，每次运动不超过 15 秒，
    并且最后一定要向 /cmd_vel 发布一个全零的 Twist。
    首先，告诉我机器人在 50 cm 以内看到了什么。
    ```

4. 然后提出你想要的，例如：
    - “我在机器人旁边放了一个杯子。它在哪里？”
    - “把 face_closest.py 复制到容器中，运行 15 秒。”
    - “我把脚放在机器人前面了。让它跟随我的脚 10 秒。”

!!! warning
    AI 助手会犯错。批准每条命令之前先检查一遍，让机器人待在地面上、远离边缘，手放在电源开关附近。
