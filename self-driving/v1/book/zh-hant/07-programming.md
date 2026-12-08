# 7. 為機器人寫程式

在本章中，你會撰寫並執行兩個簡短的 Python 程式：

- **面向最近的物體。**機器人會原地轉向 25 cm 內的任何東西。這個程式很小，在你的桌上就能試。
- **跟著我走。**機器人會跟著它前方最近的物體，保持 40 cm 的距離。慢慢走，它就會跟著你的腳。

每個程式都先在模擬環境中試（第 6 章），再在實體機器人上試。不需要任何機器人理論：複製程式碼、執行它，然後看著機器人動起來。每個程式後面都有簡短的說明。

## 機器人程式如何和機器人溝通

機器人軟體建立在 ROS 2 之上，程式之間透過有名稱的*主題*（topic）交換訊息。你的程式只用到兩個：

- `/scan`：光達的距離讀數，每秒大約掃描一整圈五次。
- `/cmd_vel`：行駛指令，包含前進速度和轉向速度。第 3 章的鍵盤遙控程式也是把指令送到這裡。

每個程式都會讀取 `/scan`，決定要怎麼移動，再把指令送到 `/cmd_vel`。同一個程式在模擬環境和實體機器人上都能執行。

## 為你的程式碼建立資料夾

機器人軟體在 Docker 容器中執行，你在容器內儲存的所有東西，都會在容器結束時消失。所以請把程式放在電腦上，再把資料夾和容器共用。

1. 建立資料夾 `C:\robot_code`。
2. 依照第 6 章啟動模擬用的容器，並為程式碼資料夾多加一個 `-v` 選項：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    在容器內，`C:\robot_code` 會顯示為 `/root/code`。

<div class="page-break"></div>

3. 把兩個程式下載到這個資料夾：

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/zh-hant/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/zh-hant/follow_me.py
    ```

    你也可以照著本章自己輸入：用任何文字編輯器（例如記事本）把每個程式存到 `C:\robot_code`，存檔類型選 **All files**（所有檔案）。

!!! note "Ubuntu 電腦"
    使用第 8 章的 Ubuntu `docker run` 指令，加上 `-v ~/robot_code:/root/code`，並把你的程式放在 `~/robot_code`。

## 程式 1：面向最近的物體

### 在模擬環境中試試看

1. 在第一個容器終端機中，啟動模擬世界：

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. 在第二個容器終端機中，把紅球放在機器人右邊 30 cm 處：

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    機器人的起始位置是 `x = -2.0`、`y = -0.5`，面向 `x` 方向。放置物體時一定要避免和機器人重疊；在機器人身上生成的球會把機器人撞開。

3. 執行程式：

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. 看著機器人向右轉，直到面向球。終端機會顯示機器人看到的東西，`0` 代表正前方：

    ```
    最近的物體：0.17 m，方向   -1 度
    ```

5. 在 Gazebo 視窗中按 **T**（平移模式），把球拖到機器人附近的另一個位置，看它再轉一次。超過 25 cm 的東西都會被忽略。
6. 按 **Ctrl+C** 停止程式。程式結束前會先讓車輪停下。

### 程式碼

```python
"""原地轉向，面向 25 cm 內最近的物體。

在機器人軟體的容器中執行：  python3 face_closest.py
按 Ctrl+C 停止。
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # 公尺：忽略比這更遠的東西
TURN_SPEED = 1.0     # 弧度/秒，最大值
ON_TARGET = math.radians(5)  # 夠接近了：停止轉向


def robot_angle(scan, i):
    """機器人看到的掃描點 i 的角度：0 = 正前方，+ = 左，- = 右。

    機器人的光達是倒裝的，所以它的角度方向相反，而且從後方開始算。
    用 180 度減去掃描角度，兩個問題一次解決。
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # 換算到 -180..180 度


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # 找出 MAX_DISTANCE 內最近的有效點。
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'最近的物體：{closest:.2f} m，方向 {math.degrees(angle):4.0f} 度')
            if abs(angle) > ON_TARGET:
                # 轉向它：角度為正就往左轉，為負就往右轉。
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # 空的 Twist 代表「停止」


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # 由我們自己處理 Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # 結束前先讓車輪停下
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### 運作原理

- 每當 `/scan` 上有新的光達掃描資料進來，就會執行 `on_scan`。
- 迴圈會檢查所有距離讀數，留下 25 cm 內最近的那一個。
- `robot_angle` 把讀數在掃描資料中的位置，換算成機器人周圍的角度：`0` 是正前方，正值在左邊，負值在右邊。
- 如果物體偏離超過 5 度，機器人就會轉向它。轉向速度隨角度增加，所以對準時會逐漸放慢。`twist.angular.z` 就是轉向速度。
- 把空的 `Twist` 發布到 `/cmd_vel`，機器人就會停下。

### 在機器人上試試看

1. 依照第 3 章讓機器人上電，啟動容器時加上程式碼資料夾：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    接著執行 `ros2 launch kaiaai_bringup physical.launch.py`，並打開機器人的電源。

2. 把機器人放在桌上，遠離牆壁和其他物體。
3. 在第二個容器終端機中，執行 `python3 /root/code/face_closest.py`。
4. 把手或一個小物體（例如杯子）放在離機器人約 15–20 cm 的地方，四處移動。機器人會轉過去面向它。把杯子放在機器人的左前方時，輸出會像這樣：

    ```
    最近的物體：0.14 m，方向   52 度
    最近的物體：0.14 m，方向   52 度
    ...
    最近的物體：0.14 m，方向   -2 度
    ```

    杯子一開始在左邊 52 度；機器人面向它之後，角度降到約 0，機器人就停下來。

    ![機器人已經轉過去面向杯子。筆電在 RViz 中顯示即時的光達掃描。](frames/robot_faces_cup.jpg)



!!! tip "哪邊是前面？"
    在依賴機器人的動作之前，先檢查印出的內容：把物體放在機器人正前方，應該顯示約 `0 度`；放在左邊，約 `90`；放在右邊，約 `-90`。

## 程式 2：跟著我走

### 在模擬環境中試試看

1. 重新啟動模擬（按 `Ctrl+C`，再重新啟動 `world.launch.py`），讓機器人回到起始位置，面向 `x` 方向。
2. 把球放在機器人前方 70 cm 處：

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. 執行程式：

    ```
    python3 /root/code/follow_me.py
    ```

4. 機器人會朝球前進，在離球約 40 cm 處停下：

    ```
    跟隨中：0.40 m，方向    3 度
    ```

5. 在 Gazebo 中，把球（**T**）拖遠一點或拖到側邊。機器人會跟上。把球拖近，機器人就會後退。
6. 按 **Ctrl+C** 停止。

### 程式碼

```python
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
```

### 運作原理

- 機器人只看正前方 60 度的錐形範圍（`SEE_ANGLE`，左右各 30 度），距離最遠 1 m（`SEE_DISTANCE`）。這個範圍內最近的東西，就是它要跟隨的目標。
- 前進速度取決於距離：太遠就前進；太近就後退；在 40 cm（`KEEP_DISTANCE`）時保持不動。`twist.linear.x` 就是前進速度。
- 轉向速度讓機器人朝向物體，和程式 1 一樣。
- 如果錐形範圍內沒有東西，機器人就會停下。

### 在機器人上試試看

1. 和程式 1 一樣讓機器人上電，然後把它放在空曠處的地板上。
2. 站在它前方約 60 cm 處，執行 `python3 /root/code/follow_me.py`。
3. 慢慢往後退。機器人會跟著你的腳。往它走過去，它就會後退。以下是我把腳放在機器人前方、四處移動時的輸出：

    ```
    跟隨中：0.66 m，方向   25 度
    跟隨中：0.55 m，方向   -2 度
    跟隨中：0.57 m，方向   30 度
    跟隨中：0.37 m，方向   -4 度
    跟隨中：0.29 m，方向    0 度
    ```

    ![機器人跟著我的腳。](frames/robot_follows_foot.jpg)

4. 按 **Ctrl+C** 停止。

!!! warning
    清空周圍區域，從慢速開始，手隨時準備按 **Ctrl+C**。機器人會跟著它前方最近的任何東西，那可能是椅腳，而不是你。

## 改成你自己的版本

每個設定都是程式開頭的一個具名數值。改一個值、存檔，再重新執行程式：

- **面向最近的物體：**設定 `MAX_DISTANCE = 0.5`，對 50 cm 內的物體做出反應。
- **跟著我走：**設定 `KEEP_DISTANCE = 0.6`，跟得遠一點；或設定 `SEE_ANGLE = math.radians(15)`，讓視野窄一點，比較不會誤跟椅腳。
- **速度：**調低 `TURN_SPEED`、`MAX_SPEED` 或 `MAX_TURN`，讓動作更平緩。

讓 `MAX_SPEED` 遠低於機器人約 0.4 m/s 的最高速度。

## 讓 AI 助理駕駛你的機器人

能在你電腦上執行指令的 AI 程式設計助理（例如 Claude Code），可以透過同一個容器控制機器人：查看光達掃描、執行你的程式、送出行駛指令，全部只要用一般的口語提出要求。本章的程式就是這樣在實體機器人上測試的。

1. 安裝一個能在你電腦上執行終端機指令的 AI 程式設計助理。
2. 依照第 3 章讓機器人上電，讓 `makerspet` 容器執行中，並且機器人已連線。
3. 在第一則訊息中，告訴助理它需要的資訊和你的安全規則：

    ```
    我的機器人軟體在名為 makerspet 的 Docker 容器中執行，機器人已經連線。
    用這個方式在容器中執行指令：docker exec makerspet bash -lc "<指令>"
    光達掃描在 /scan；行駛指令送到 /cmd_vel（geometry_msgs/Twist）。
    掃描角度是鏡像的：機器人周圍的角度等於 180 度減去掃描角度。
    規則：先看再動，速度保持在 0.15 m/s 以下，每次動作限制在 15 秒內，
    最後一定要發布一個全零的 Twist 到 /cmd_vel。
    首先，告訴我機器人在 50 cm 內看到了什麼。
    ```

4. 然後提出你的要求，例如：
    - 「我在機器人旁邊放了一個杯子。它在哪裡？」
    - 「把 face_closest.py 複製到容器裡，執行 15 秒。」
    - 「我把腳放在機器人前面。讓它跟著我的腳走 10 秒。」

!!! warning
    AI 助理會犯錯。核准每個指令之前都要先檢查，讓機器人待在地板上、遠離邊緣，手隨時準備去按電源開關。
