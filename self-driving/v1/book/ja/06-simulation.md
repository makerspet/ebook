# 6. シミュレーションで練習する（ロボット不要）

動画（英語）：[Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

関連記事（英語）：[Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

この章は、PCのソフトウェアをインストールした後ならいつでも、キットが届く前でも進められます。3DロボットシミュレーターGazeboの中で、シミュレーション上のMaker's Pet Miniロボットが仮想のリビングルームを走ります。ロボットはシミュレーション上のLiDARで「見て」、実機と同じROS2の地図作成（SLAM）とナビゲーション（Nav2）のソフトウェアを動かします。次のことを行います。

1. DockerコンテナとGazeboシミュレーションを起動する
2. キーボードでロボットを操縦する
3. SLAMとNav2を起動し、RVizで地図ができていく様子を見る
4. 部屋を探索し終えるまで、地図上のゴールへロボットを送る
5. 地図をPCに保存する

ソフトウェアをインストール済みなら、約15分で終わります。動画はWindowsで収録していますが、関連記事にあるUbuntu用のコマンドもこの章に載せています。

!!! note "最初に必要なもの"
    - **Windows PC：** 第2章のとおりにインストールしたWSL2、Docker Desktop、VcXsrv Xサーバー（XLaunch）、Windows PowerShell、`kaiaai/kaiaai:iron` Dockerイメージ。
    - **Ubuntu PC：** 第8章のとおりにインストールしたDocker Engine、Terminator、`kaiaai/kaiaai:iron`イメージ。
    - どちらの場合も、Arduinoとファームウェアの手順は飛ばしてかまいません。
    - 任意：保存した地図を見るための[XnView](https://www.xnview.com/)（または任意の`.pgm`ビューアー）。

## Docker、Xサーバー、PowerShellを起動する（Windows）

1. **Docker Desktop**を起動し、「Starting the Docker Engine…」が終わるまで待ちます。
2. **Images**タブで、タグが`iron`の`kaiaai/kaiaai`が一覧にあることを確認します。ない場合は、第2章のとおりにpullします。

![kaiaai/kaiaai:ironイメージがあるDocker Desktopが動いています。](yt:7RVY4gUWgz4@0:32)

3. **XLaunch**を起動します。**Multiple windows**のまま、**Display number**を`0`（デフォルトの`-1`ではなく）にし、第2章のとおりにウィザードを最後まで進めます。GazeboとRVizのウィンドウはこのXサーバーに表示されます。

![XLaunchでディスプレイ番号を0にします。](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. **Windows PowerShell**を起動します。

!!! tip
    次の`docker run`コマンドは、`C:\maps`をコンテナの`/root/maps`として共有します。そのため、Docker内で保存した地図はPCに残ります。

## Dockerコンテナを起動する

1. PowerShellでコンテナを起動します（入力ミスを防ぐため、コマンドは関連記事からコピーしてください）。

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   プロンプトが`root@655461ab2cde:/ros_ws#`のような表示に変わります。`--name makerspet`を付けておくと、後で同じコンテナのターミナルをさらに開けます。

![コンテナが動いています。プロンプトはroot@で始まります。](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. ターミナルをさらに2つ開きます。私はウィンドウをペインに分割しています（Windows Terminalでは**Alt+Shift+-**を押します）。タブやウィンドウでもかまいません。
3. 新しいターミナルのそれぞれで、実行中のコンテナに入ります。

    ```
    docker exec -it makerspet bash
    ```

![docker execで同じコンテナに2つ目のペインを開いたところ。](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    新しいペインやタブは、普通のPowerShell（`PS C:\Users\...>`）で始まります。ここではROS2のコマンドは動きません。先に`docker exec -it makerspet bash`を実行し、プロンプトが`root@`で始まることを確認してください。私は動画でこの間違いをしています。

![おっと、このros2コマンドはPowerShellに入力されています。先にdocker execを実行してください。](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Ubuntu PCの場合

代わりに、関連記事にある次のコマンドを使います（Terminatorを3つのターミナルに分割します）。

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

地図は`~/maps`に保存されます。

## Gazeboシミュレーションを起動する

1. コンテナの1つ目のターミナルで、シミュレーションの世界を起動します。

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Gazeboのウィンドウが開くまで待ちます。初回の起動には時間がかかります。ターミナルに`Successfully spawned entity [makerspet_mini]`と表示されます。

<div class="pair" markdown="1">
![Gazeboが起動しています。](yt:7RVY4gUWgz4@2:08)
![仮想のリビングルーム。ロボットは下のほうにある小さな赤い円盤です。](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    ALSAや`Could not open playback device`のエラーは無視してください。Docker内にはサウンドカードがありません。

!!! tip "Gazeboでの視点の操作"
    マウスホイールでズームし、ドラッグで視点を移動します。大きな赤いボールはただの物体です。ロボットは、上に黒いLiDARが載った小さな赤い円盤です。

## ロボットを手で操縦する

1. コンテナの2つ目のターミナルで、キーボードによる遠隔操作を起動します。

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. 使えるキーが表示されます。

   - `w` / `x`：直進（前進）速度を上げる / 下げる
   - `a` / `d`：角速度（旋回速度）を上げる / 下げる
   - `s`：まっすぐ進む（旋回をやめる）
   - `Space`：強制停止
   - `CAPS`：大きく変える
   - `Ctrl-C`：終了

![Gazeboの横に表示したteleop_keyboard。右下にキーの説明があります。](yt:7RVY4gUWgz4@2:38)

3. 遠隔操作のターミナルをクリックして操縦します。キーを押すたびに速度が少しずつ変わります。ロボットは速度を変えるまでその速度で走り続けます。止めるには**Space**を押します。

![ロボットを操縦しています。キーを押すたびに新しい速度が表示されます。](yt:7RVY4gUWgz4@3:02)

## SLAMとNav2を起動する

Gazeboと遠隔操作は動かしたままにします。

1. コンテナの3つ目のターミナルで、次を実行します。

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true`はシミュレーターの時計を使い、`slam:=True`は保存済みの地図を読み込む代わりに新しい地図を作ります。

![ナビゲーションの起動コマンド。](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RVizが開きます。SLAMを使っているときはLocalizationが`inactive`と表示されますが、これで正常です。地図上では、白が何もない床、暗い輪郭が壁や家具、灰緑色が未探索の部分です。

![DisplaysパネルとNavigation 2パネルが表示されたRViz。](yt:7RVY4gUWgz4@4:32)

!!! tip "ウィンドウの配置"
    私は地図の左端にある小さな矢印でRVizのサイドパネルを隠し、Gazeboを左、RVizを右、ターミナルを下に配置しています。RVizの幅が狭すぎると、**Nav2 Goal**ボタンがツールバーの`»`の中に隠れます。ウィンドウを広げてください。

3. 遠隔操作で少し走り回り、地図が広がる様子を見ます。

![SLAMが地図を作る間、遠隔操作で走らせています。](yt:7RVY4gUWgz4@5:34)

4. ロボットに自分で走らせる前に、**Ctrl-C**で遠隔操作を止めてください。止めないと、遠隔操作とNav2が速度指令を奪い合います。

![Ctrl-Cで遠隔操作を止めたところ。](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## ロボットをゴールへ送る

1. RVizのツールバーで**Nav2 Goal**をクリックします。

![Nav2 Goalボタン。](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. ロボットを行かせたい場所で、左ボタンをクリックしたまま押さえます。
3. 到着時にロボットが向く方向へドラッグします。緑の矢印がゴールを示します。
4. ボタンを離します。

![クリックしたまま押さえてドラッグします。緑の矢印がゴールです。](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2が経路（細いピンクの線）を計画し、ロボットがそれに沿って走ります。到着すると、ナビゲーションのターミナルに`Reached the goal!` / `Goal succeeded`と表示されます。

![Nav2が経路を計画し、ロボットがそれに沿って走ります。](yt:7RVY4gUWgz4@6:46)

6. LiDARが部屋の新しい部分を見られるように、なるべく探索済み（白い）領域の端にゴールを置き続けます。

<div class="pair" markdown="1">
![未探索の隅への遠いゴール。](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2は家具を避ける経路を計画します。](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "ロボットが動けなくなった場合"
    Navigation 2パネルの**Recoveries**のカウンターが増えていく場合は、サイドパネルを表示して**Cancel**をクリックし、もっと近いゴールを指定してください。

![ゴールをキャンセルしています。](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. 壁が閉じた輪郭になり、内側に灰緑色の部分がなくなるまで繰り返します。

![完成した地図。](yt:7RVY4gUWgz4@9:24)

!!! note
    `teleop_keyboard`を使って、部屋全体の地図を手で作ることもできます。SLAMはどちらの方法でも動きます。

## 地図を保存する

1. 空いているコンテナのターミナルで、次を実行します。

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![地図を保存するコマンド。](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. `Map saved successfully`と表示されるまで待ちます。`map.pgm`（地図の画像）と`map.yaml`（サイズ、解像度、原点）が`/root/maps`に保存されます。これはWindowsでは`C:\maps`、Ubuntuでは`~/maps`です。

![地図を保存しました：/root/maps/map.pgmとmap.yaml。](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. XnViewで`map.pgm`を開いて見てみます。

![XnViewで開いた保存済みの地図。](frames/living_room_map_viewed_in_xnview.jpg)

## すべてを終了する

1. RVizを閉じます。`navigation.rviz`を保存するか聞かれたら、レイアウトを変えるつもりでなければ**Discard**をクリックします。

![RVizを閉じるときはDiscardをクリックします。](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. ナビゲーションとGazeboのターミナルで**Ctrl-C**を押し、終了するまで待ちます。
3. コンテナの各ターミナルで`exit`と入力します。`docker run`を実行したターミナルを抜けるとコンテナが停止し、`--rm`によって削除されます。地図はPCの`C:\maps`（または`~/maps`）にあるので安全です。

![exitでコンテナを抜けます。](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
