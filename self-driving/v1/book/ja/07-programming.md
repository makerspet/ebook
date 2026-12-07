# 7. ロボットをプログラムする

この章では、短いPythonプログラムを2つ書いて動かします。

- **いちばん近い物体の方を向く。** ロボットはその場で回転し、25 cm以内にある物の方を向きます。机の上で試せる小さなプログラムです。
- **人について行く。** ロボットは前方でいちばん近い物体に、40 cmの距離を保ってついて行きます。ゆっくり歩けば、足について来ます。

どちらのプログラムも、まずシミュレーション（第6章）で試し、次に実機で試します。ロボット工学の理論は必要ありません。コードをコピーして実行し、ロボットの動きを見るだけです。各プログラムの後に短い説明があります。

## ロボットのプログラムはどうやってロボットとやり取りするか

ロボットソフトウェアはROS 2の上に作られています。ROS 2では、プログラムどうしが名前の付いた*トピック*でメッセージをやり取りします。この章のプログラムが使うのは次の2つだけです。

- `/scan`：LiDARの距離の測定値。1周分を1秒に約5回送ります。
- `/cmd_vel`：走行指令。前進速度と旋回速度です。第3章のキーボード遠隔操作アプリも、ここに指令を送っています。

各プログラムは`/scan`を読み、どう動くかを決めて、`/cmd_vel`に指令を送ります。同じプログラムが、シミュレーションでも実機でも動きます。

## コード用のフォルダーを用意する

ロボットソフトウェアはDockerコンテナの中で動き、コンテナ内に保存したものはコンテナの終了時にすべて消えます。そこで、プログラムはPCに置き、そのフォルダーをコンテナと共有します。

1. `C:\robot_code`フォルダーを作ります。
2. 第6章と同じようにシミュレーション用のコンテナを起動します。ただし、コード用フォルダーのための`-v`オプションを1つ追加します。

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    コンテナ内では、`C:\robot_code`は`/root/code`として見えます。

<div class="page-break"></div>

3. 2つのプログラムをそこにダウンロードします。

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ja/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/ja/follow_me.py
    ```

    この章のリストを見て入力してもかまいません。メモ帳などのテキストエディターで、ファイルの種類に**All files**（すべてのファイル）を選び、それぞれを`C:\robot_code`に保存します。

!!! note "Ubuntu PCの場合"
    第8章のUbuntu用`docker run`コマンドに`-v ~/robot_code:/root/code`を追加して使い、プログラムは`~/robot_code`に置きます。

## プログラム1：いちばん近い物体の方を向く

### シミュレーションで試す

1. コンテナの1つ目のターミナルで、シミュレーションの世界を起動します。

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. コンテナの2つ目のターミナルで、ロボットの右30 cmの位置に赤いボールを置きます。

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    ロボットは`x = -2.0`、`y = -0.5`の位置から、`x`軸の方向を向いてスタートします。物体は必ずロボットと重ならない位置に置いてください。ロボットの上に出現させたボールは、ロボットをはじき飛ばします。

3. プログラムを実行します。

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. ロボットが右に回転し、ボールの方を向くのを確認します。ターミナルには、ロボットに見えているものが表示されます。`0`は正面を意味します。

    ```
    いちばん近い物体: 0.17 m、方向   -1 度
    ```

5. Gazeboのウィンドウで**T**（移動モード）を押し、ボールをロボットの近くの別の場所へドラッグして、ロボットがまた回転する様子を見ます。25 cmより遠い物は無視されます。
6. **Ctrl+C**を押してプログラムを止めます。プログラムは終了する前にホイールを止めます。

### プログラム

```python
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
```

### しくみ

- `on_scan`は、`/scan`に新しいLiDARのスキャンが届くたびに実行されます。
- ループはすべての距離の測定値を調べ、25 cm未満でいちばん近いものを残します。
- `robot_angle`は、測定値のスキャン内での位置を、ロボットを中心とした角度に変換します。`0`が正面、プラスが左、マイナスが右です。
- 物体が5度より大きくずれていれば、ロボットはその方へ回転します。回転速度は角度に比例するので、向きがそろうにつれて遅くなります。`twist.angular.z`が回転速度です。
- 空の`Twist`を`/cmd_vel`に送ると、ロボットは止まります。

### 実機で試す

1. 第3章のとおりにロボットを立ち上げます。ただし、コンテナはコード用フォルダーを追加して起動します。

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    次に`ros2 launch kaiaai_bringup physical.launch.py`を実行し、ロボットの電源を入れます。

2. ロボットを机の上の、壁やほかの物から離れた場所に置きます。
3. コンテナの2つ目のターミナルで、`python3 /root/code/face_closest.py`を実行します。
4. 手やコップなどの小さな物をロボットから15〜20 cmほどの所にかざし、あちこちに動かします。ロボットはその方へ回転します。ロボットの左前にコップを置いたときの出力は次のようになります。

    ```
    いちばん近い物体: 0.14 m、方向   52 度
    いちばん近い物体: 0.14 m、方向   52 度
    ...
    いちばん近い物体: 0.14 m、方向   -2 度
    ```

    コップは最初、左に52度の位置にあります。ロボットがコップの方を向くと角度はほぼ0になり、ロボットは止まります。

    ![ロボットがコップの方を向きました。ノートPCにはRVizでリアルタイムのLiDARスキャンが表示されています。](frames/robot_faces_cup.jpg)



!!! tip "前はどちら？"
    ロボットの動きに頼る前に、出力を確認してください。ロボットの正面に物をかざすと約`0 度`、左なら約`90`、右なら約`-90`と表示されるはずです。

## プログラム2：人について行く

### シミュレーションで試す

1. シミュレーションを起動し直し（`Ctrl+C`を押して`world.launch.py`を再起動）、ロボットをスタート地点に戻して`x`軸の方向を向かせます。
2. ロボットの前方70 cmにボールを置きます。

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. プログラムを実行します。

    ```
    python3 /root/code/follow_me.py
    ```

4. ロボットはボールに向かって走り、ボールから約40 cmの所で止まります。

    ```
    追従中: 0.40 m、方向    3 度
    ```

5. Gazeboで、ボールを（**T**で）少し遠くや横へドラッグします。ロボットがついて来ます。近くへドラッグすると、ロボットは後ろに下がります。
6. **Ctrl+C**を押して止めます。

### プログラム

```python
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
```

### しくみ

- ロボットが見るのは、正面の60度の扇形の範囲（`SEE_ANGLE`、左右に30度ずつ）で、距離1 m以内（`SEE_DISTANCE`）だけです。この範囲でいちばん近いものについて行きます。
- 前進速度は距離の差で決まります。遠すぎれば前進し、近すぎれば後退し、40 cm（`KEEP_DISTANCE`）ならその場に止まります。`twist.linear.x`が前進速度です。
- 旋回速度は、プログラム1と同じように物体の方へ向きを変えます。
- 扇形の範囲に何もなければ、ロボットは止まります。

### 実機で試す

1. プログラム1と同じようにロボットを立ち上げ、広い場所の床に置きます。
2. ロボットの前方約60 cmに立ち、`python3 /root/code/follow_me.py`を実行します。
3. ゆっくり後ろに下がります。ロボットは足について来ます。ロボットの方へ近づくと、ロボットは下がります。ロボットの前に私の足を置いて動かしたときの出力です。

    ```
    追従中: 0.66 m、方向   25 度
    追従中: 0.55 m、方向   -2 度
    追従中: 0.57 m、方向   30 度
    追従中: 0.37 m、方向   -4 度
    追従中: 0.29 m、方向    0 度
    ```

    ![私の足について来るロボット。](frames/robot_follows_foot.jpg)

4. **Ctrl+C**を押して止めます。

!!! warning
    周囲を片付け、ゆっくり始め、いつでも**Ctrl+C**を押せるようにしておいてください。ロボットは前方でいちばん近いものについて行くので、あなたではなく椅子の脚を追いかけるかもしれません。

## 自分好みに変える

設定はすべて、各プログラムの先頭に名前付きの値として書いてあります。値を1つ変えてファイルを保存し、プログラムを実行し直してください。

- **いちばん近い物体の方を向く：** `MAX_DISTANCE = 0.5`にすると、50 cm以内の物体に反応します。
- **人について行く：** `KEEP_DISTANCE = 0.6`にするともっと離れてついて来ます。`SEE_ANGLE = math.radians(15)`にすると見る範囲が狭くなり、椅子の脚を拾いにくくなります。
- **速度：** `TURN_SPEED`、`MAX_SPEED`、`MAX_TURN`を下げると、動きが穏やかになります。

`MAX_SPEED`は、ロボットの最高速度である約0.4 m/sより十分低く保ってください。

## AIアシスタントにロボットを運転させる

Claude CodeのようにPC上でコマンドを実行できるAIコーディングアシスタントなら、同じコンテナを通してロボットを操作できます。LiDARのスキャンを見たり、プログラムを実行したり、走行指令を送ったりすることを、すべて普通の言葉による依頼で行えます。この章のプログラムも、そうやって実機でテストしました。

1. PC上でターミナルのコマンドを実行できるAIコーディングアシスタントをインストールします。
2. 第3章のとおりにロボットを立ち上げ、`makerspet`コンテナが動いていて、ロボットが接続している状態にします。
3. 最初のメッセージで、アシスタントに必要な情報と安全のルールを伝えます。

    ```
    私のロボットのソフトウェアはmakerspetという名前のDockerコンテナで動いていて、ロボットは接続済みです。
    コンテナ内のコマンドは次のように実行してください: docker exec makerspet bash -lc "<コマンド>"
    LiDARのスキャンは/scanにあり、走行指令は/cmd_vel（geometry_msgs/Twist）に送ります。
    スキャンの角度は反転しています。ロボットを中心とした角度は、180度からスキャン角度を引いた値です。
    ルール: 動かす前に周りを確認すること、速度は0.15 m/s未満にすること、1回の動作は15秒以内にすること、
    最後には必ず/cmd_velにゼロのTwistを送ること。
    まず、ロボットの50 cm以内に何が見えるか教えてください。
    ```

4. あとは、やりたいことを頼みます。たとえば次のようにします。
    - 「ロボットの横にコップを置きました。どこにありますか？」
    - 「face_closest.pyをコンテナにコピーして、15秒間実行してください。」
    - 「ロボットの前に足を置きました。10秒間、私の足について行かせてください。」

!!! warning
    AIアシスタントは間違えることがあります。各コマンドを承認する前に内容を確認し、ロボットは床の上で、段差の端から離して動かし、いつでも電源スイッチに手が届くようにしておいてください。
