# 4. ロボットを操縦して地図を作る

動画（英語）：[Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

この章では、PCのキーボードでロボットを操縦して家の中を走らせ、ROS2がLiDARのスキャンから地図を作ります。できた地図はPCに保存します。次の章では、ロボットがこの地図を使って自分で走ります。

組み立て、書き込み、接続が済んだロボット（第1章〜第3章）と、Windows PCにインストールしたDocker Desktop、VcXsrv、PowerShellが必要です。1〜2部屋の地図作成には15〜30分ほどかかります。

![ロボットはLiDARで部屋の地図を作り、その地図を使って自分で走ります。](yt:7uo4BGxWHCA@0:05)

## 部屋を準備する

LiDARが見ているのは、レーザーの高さにある薄い水平な一断面だけです。そのため、LiDARには見えないものがあります。

!!! update "動画の収録後に変わった点"
    - LiDARが検出できない物は、段ボールなどでふさいでください。黒い物（光を反射しない）、透明な物、低すぎてレーザーの面に届かない物、非常に細い物やすき間の多い物（細かい網など）、近赤外線で強く照らされた物（日光、白熱電球）、鏡や反射の強い物です。
    - ロボットは、毛足の長いカーペットや高さ約5 mm（1/5″）を超える段差を越えられません。
    - 地図作成中は周囲を動かさないでください。たとえば、ドアを開け閉めしないでください。
    - 床を片付けて、障害物どうしの間隔を十分に空けてください。
    - 斜めのスロープはふさいでください。スロープはレーザーの面を傾け、地図を台無しにします。

## ロボットソフトウェアを起動する

1. Docker Desktopが動いていることを確認します。

2. RVizがウィンドウを開くのに必要なXサーバーを起動します。XLaunchを実行し、**Multiple windows**のまま**Display number**を`0`にして、残りは**Next**で進め、**Finish**をクリックします。システムトレイにアイコンが表示されます。

    ![XLaunchでDisplay numberを0にします。](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Windows PowerShellを起動します。
4. PowerShellのウィンドウをクリックし、**Alt+Shift+-**を押して水平に分割します。上、中、下の3つのペインになるまで繰り返します。

5. **上**のウィンドウで、ロボットソフトウェアを起動します。

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    第3章のコマンドに`-v c:\maps:/root/maps`を加えています。これで、Windowsの`C:\maps`とコンテナ内の`/root/maps`（`~/maps`）が共有されます。これがないと、コンテナの終了時に`--rm`が地図を削除してしまいます。

    ![mapsフォルダーを共有してDockerイメージを起動します。](yt:7uo4BGxWHCA@1:23)

6. **中**と**下**のウィンドウで、同じコンテナのシェルを開きます。

    ```
    docker exec -it makerspet bash
    ```

    それぞれに`root@...:/ros_ws#`というプロンプトが表示されます。

    ![docker execでシェルをさらに2つ開きます。](yt:7uo4BGxWHCA@1:30)

7. 起動メッセージの`https://github.com/kaiaai/kaiaai`をクリックし、**Command cheat sheets** › **Operate a physical robot**までスクロールして、コマンドをコピー＆ペーストします。

    ![実機ロボット用のコマンド早見表。](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## ロボットを立ち上げる

1. **上**のウィンドウで、ROS2と、ロボットの接続先になるmicro-ROSエージェントを起動します。

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![上のウィンドウでROS2とmicro-ROSを起動します。](yt:7uo4BGxWHCA@1:52)

2. ロボットの電源を入れ、床に置きます。

    <div class="pair" markdown="1">
    ![電源スイッチを入れます。](yt:7uo4BGxWHCA@1:58)
    ![ロボットを床に置きます。](yt:7uo4BGxWHCA@2:02)
    </div>

3. ロボットが接続すると、上のウィンドウにLiDARのモデルを含むロボットのメッセージが表示されます。

    ![ロボットが接続しました。](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    WiFi経由では、`message(s) lost`や`RESULT_CRC_ERROR`の行がときどき出るのは正常です。これを減らすには、ロボットに強いWiFi信号が届くようにし、ロボットの動作中はネットワークを混雑させないでください。たとえば、同じWiFiにつないだ別のPCやスマートフォンで動画をストリーミングしないでください。

## 遠隔操作と地図作成を始める

1. **下**のウィンドウで、キーボードによる遠隔操作を起動します。

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![下のウィンドウで遠隔操作を起動します。](yt:7uo4BGxWHCA@2:15)

2. **中**のウィンドウで、SLAM（自己位置推定と地図作成を同時に行う技術）付きのNav2とRVizを起動します。

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![中のウィンドウで地図作成を起動します。](yt:7uo4BGxWHCA@2:27)

3. 数秒後にRVizが開き、地図ができ始める様子が表示されます。

    ![ロボットの周りに地図ができ始めます。](yt:7uo4BGxWHCA@2:38)

!!! note
    コマンドリファレンスには、「Create a map while driving manually」の項に`ros2 launch kaiaai_bringup cartographer.launch.py`も載っています。動画では`navigation.launch.py slam:=True`を使っています。

## 走り回って部屋の地図を作る

1. **下**のウィンドウをクリックして、キー入力を受け取れるようにします。
2. ロボットを操縦します。

    | キー | 動作 |
    |---|---|
    | `w` / `x` | 直進（前進）速度を上げる / 下げる |
    | `a` / `d` | 角速度（旋回速度）を上げる / 下げる |
    | `s` | まっすぐ進む |
    | `CAPS` | 大きく変える |
    | `Space` | 強制停止 |
    | `CTRL-C` | 終了 |

    キーを押すたびに速度が一段ずつ変わります。速度を変えるか`Space`を押すまで、ロボットは動き続けます。

    ![遠隔操作のキー。](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. できるだけゆっくり走らせてください。動画では0.05 m/sと0.2 rad/sを使っています。停止状態からキーを1〜2回押した速さです。

    ![きれいな地図を作るには、ゆっくり走らせます。](yt:7uo4BGxWHCA@2:53)

4. 壁に沿って走り、家具の周りを回りながらすべての部屋を訪れ、地図のすき間がなくなるまで続けます。

    ![ロボットが探索するにつれて地図が広がります（16倍速）。](yt:7uo4BGxWHCA@3:10)

!!! update "動画の収録後に変わった点"
    **地図が斜めにずれたり歪んだりする場合：** ゆっくり走り、ゆっくり旋回してください。速く動くとSLAMが大きく歪みます。`ros2 launch kaiaai_bringup monitor_robot.launch.py`でセンサーを確認し、まずは単純な部屋（中央に障害物が1つ）から始めてください。

    **地図が歪む、またはロボットが地図からずれていく場合：** ホイールの速度が指令と合っていない可能性があります。たいていは`config.yaml`のエンコーダーPPR（1回転あたりのパルス数）の誤りが原因です。`ros2 param get /pet motor.encoder.ppr`で値を読み出します。測るには、ホイール1回転分のエンコーダーのカウントを数え、4で割ります（ファームウェアは直交信号のエッジを数えるためPPRを4倍します）。正しいPPRと実際に出せるMax RPMを設定し、スケッチデータを書き込み直してください。

    **まっすぐ走らせるとスキャンが横に滑る場合：** 回転が正しく見え、オドメトリーも較正済みなら、LiDARがURDFのフレームに対して回転した向きで取り付けられています。レーザーのジョイントのrpyにヨー方向のずれを加えてください。LiDARを180°逆向きに取り付けた場合は3.14 radを加えます。

## 地図を保存して終了する

1. **下**のウィンドウをクリックし、**Ctrl+C**を押して遠隔操作を止めます。

2. 同じウィンドウで地図を保存します。

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    これで`C:\maps`に`map.pgm`（画像）と`map.yaml`（解像度と原点）が書き出されます。`Map saved successfully`と表示されるまで待ちます。

    ![地図を保存します。](yt:7uo4BGxWHCA@4:23.5)

    ![地図の保存に成功しました。](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. 中と上のウィンドウで**Ctrl+C**を押し、プロセスが終了するまで待ちます。

    ![Ctrl+Cですべてのタスクを終了します。](yt:7uo4BGxWHCA@4:30)

4. 各シェルで`exit`と入力し、PowerShellを閉じます。
5. ロボットの電源を切ります。

!!! update "動画の収録後に変わった点"
    `--rm`を付けると、コンテナ内で行った変更は破棄されます（地図は`C:\maps`にあるので安全です）。編集した設定ファイルなど、ほかの変更を残したい場合は、コンテナを終了する*前に*、別のPowerShellウィンドウから実行中のコンテナをコミットしてください。

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    WiFiの認証情報などの秘密情報を含むイメージは、コミットしたり公開したりしないでください。

## 地図を見る

1. エクスプローラーを開き、アドレスバーに`C:\maps`と入力します。

    ![エクスプローラーでC:\mapsを開きます。](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgmとmap.yaml。](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. PGMを表示できるビューアーで`map.pgm`を開きます。動画と同じWindows版GIMP（https://www.gimp.org/downloads/）か、より軽いXnViewを使います。白は何もない空間、黒は障害物、灰色は未探索の部分です。

    ![GIMPで開いた地図。](yt:7uo4BGxWHCA@5:12)

3. 地図が回転して表示される場合は、GIMPの**View › Flip & Rotate › Rotate 90° counter-clockwise**（または合うもの）を使います。これは表示を回転させるだけで、ファイルは変わりません。

    ![GIMPで表示を回転させます。](yt:7uo4BGxWHCA@5:18)

!!! tip
    `map.pgm`を編集して保存し直さないでください。ロボットは次の章で、これを`map.yaml`と一緒に使います。

きれいな地図では、壁がまっすぐで、輪郭が閉じていて、余計な点がほとんどありません。自分の地図がずっと乱れている場合は、床を片付け、もっとゆっくり走らせて、地図を作り直してください。

![きれいな地図。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

次は、この地図を使ってロボットに自分で走らせます。
