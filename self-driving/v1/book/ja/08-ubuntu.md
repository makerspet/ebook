# 8. Ubuntu PCを使う場合

動画（英語）：[Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

この章では、第2章と第3章の内容を**Ubuntu 22.04**のPCで行います。違いは次のとおりです。ユーザーにシリアルポートへのアクセス権を与え、ESP32の書き込みツールが必要とするPythonの部品を2つインストールし、Docker Desktopの代わりにDocker Engineを使い、Xサーバーを動かす代わりにX11ディスプレイをコンテナと共有します。Windowsと同じ手順は簡潔にして、第3章を参照する形にしています。

Dockerイメージのダウンロード時間に加えて、約1時間を見込んでください。組み立てたロボット、ESP32用のUSBケーブル、2.4 GHzのWiFiネットワークが必要です。

![Ubuntu 22.04でのソフトウェアのインストールと立ち上げ。](yt:fHPyjVdTNg4@0:21)

## Arduino IDE 1.8.19をインストールする

1. arduino.ccで**Software**をクリックし、**Legacy IDE (1.8.X)**までスクロールして、**Linux 64 bits**用の**Arduino IDE 1.8.19**をダウンロードします（**Just download**を選べば寄付をせずにダウンロードできます）。

   ![64ビットLinux用のLegacy IDE 1.8.19をダウンロードする。](yt:fHPyjVdTNg4@0:38)

2. ターミナルを開きます。**Apps**のグリッドをクリックし、`terminal`と入力して、Terminalのアイコンを右クリックし、**Add to Favorites**を選びます。
3. アーカイブを展開します（**Tab**キーでファイル名を補完できます）。

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Arduinoのアーカイブを展開する。](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. インストールスクリプトを実行します。システム全体にインストールするため、パスワードを求められます。

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![インストールスクリプトが「done!」で終わる。](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. **Apps**で**Arduino IDE**をFavoritesに追加し、起動します。

## ESP32のツールチェーンを追加する

第3章と同じです。

1. **File → Preferences**で、**Additional Boards Manager URLs**に次のURLを貼り付けます。

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![EspressifのボードURLを追加する。](yt:fHPyjVdTNg4@1:58)

2. **Tools → Board → Boards Manager**で、**Type**を**Contributed**にし、**esp32 by Espressif Systems**を探して、**2.0.17**を選び、**Install**をクリックします。

   ![esp32のバージョン2.0.17をインストールする。](yt:fHPyjVdTNg4@2:12)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module**を選びます。

   ![ESP32 Dev Moduleを選ぶ。](yt:fHPyjVdTNg4@2:25)

!!! update "動画の収録後に変わった点"
    ESP32ボードパッケージは**2.0.17**のままにしてください。2.0.15ではHardwareSerialが壊れていて、ファームウェアはコンパイルできてもLiDARがデータを返しません。3.xではファームウェアが必要とする`ledcAttachPin`/`ledcSetup`が削除されています。

## シリアルポートへのアクセス権を得てpyserialをインストールする

Ubuntuでは、`dialout`グループのメンバーしかシリアルポートを開けません。また、ESP32の書き込みツール（`esptool.py`）にはPython関連の修正が2つ必要です。

1. ユーザーを`dialout`に追加します（動画では`YOUR_USERNAME`は`ilia`です）。

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. グループへの追加を有効にするため、**PCを再起動します**。

3. pipとPythonのシリアルライブラリをインストールします。

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserialがインストールされた。](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   `pyserial-miniterm`と`pyserial-ports`がPATHにないという警告は無視してかまいません。Arduino IDEはこれらを使いません。

!!! tip "書き込みが「No module named 'serial'」で失敗する"
    pyserialがないと、書き込みは`ModuleNotFoundError: No module named 'serial'`と`Error compiling for board ESP32 Dev Module.`で終わります。上の2つのコマンドを実行して、もう一度書き込んでください。

## ファームウェアをダウンロードしてスケッチブックにコピーする

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)で**Releases**をクリックし、最新リリースの**Assets**を開いて**Source code (tar.gz)**をダウンロードします。

   ![最新のファームウェアリリースをダウンロードする。](yt:fHPyjVdTNg4@3:21)

2. 展開して、その中身をスケッチブック（`~/Arduino`）にコピーします。動画ではリリース0.8.4を使っています。ダウンロードしたファイルのバージョン番号に置き換えてください。

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls`で`kaiaai-esp32`（スケッチ）、`libraries`、`LICENSE`、`README.md`、`tools`が表示されるはずです。`tools`には**ESP32 Sketch Data Upload**用の**ESP32FS**プラグインが入っているので、Windowsと違ってSPIFFSプラグインを別にインストールする必要はありません。

3. ESP32の書き込みツールは`python`を呼び出しますが、Ubuntu 22.04には`python3`しかありません。リンクを作ります。

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![ファームウェアをコピーし、pythonのリンクを作成した。](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists`と表示されたら、リンクはすでにあります（たとえば`python-is-python3`によるもの）。この手順は飛ばしてください。

## ファームウェアを書き込む

1. 新しいライブラリとESP32FSを読み込ませるため、Arduino IDEを再起動します。
2. `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino`を開きます（**File → Open**）。
3. ロボットをつなぐ**前に**、**Tools → Port**に表示されるポートを確認しておきます。私のPCでは、内蔵シリアルポートの`/dev/ttyS0`しかありません。

   ![つなぐ前は/dev/ttyS0だけが表示される。](yt:fHPyjVdTNg4@4:23)

4. ロボットの電源スイッチを**OFF**にしたまま、ESP32を接続します。
5. **Tools → Port**で、新しく現れたポート（通常は`/dev/ttyUSB0`）を選びます。

   ![/dev/ttyUSB0を選ぶ。](yt:fHPyjVdTNg4@4:39)

    !!! tip
        接続の前後で`ls /dev/ttyUSB*`を実行する方法もあります。新しく現れたものがロボットです。

6. **Upload**をクリックします。出力に`Connecting....`と表示されたら、**BOOT**ボタンを3〜5秒押し続けます。

   ![IDEが接続している間、BOOTを3〜5秒押し続ける。](yt:fHPyjVdTNg4@4:50)

## 設定データを書き込む

スケッチの`data`フォルダーには、ボードのESP32のピンと、ロボットの特性（ベースとホイールの直径、ホイール間隔、モーターの種類、エンコーダーのパルス数など）を記述したYAMLファイルが入っています。

1. **Ctrl+K**（**Sketch → Show Sketch Folder**）を押し、`data`フォルダーを開きます。
2. 使っているボードとロボットに合うYAMLファイルを残し、ほかの`config*.yaml`ファイルは削除します。BLD-120MM-PACK（Miniボディ、BDC-30Pボード）なら、`config_mini_bdc_30p.yaml`を残します。

   ![config_mini_bdc_30p.yamlを残す。](yt:fHPyjVdTNg4@5:12)

3. そのファイル名を`config.yaml`に変更します。

   ![config.yamlに名前を変更する。](yt:fHPyjVdTNg4@5:22)

4. ESP32を抜いて、もう一度接続します。
5. **Tools → ESP32 Sketch Data Upload**を選び、接続中に**BOOT**を3〜5秒押し続けます。

   ![Tools → ESP32 Sketch Data Upload。](yt:fHPyjVdTNg4@5:41)

6. 終わったら、ESP32を抜いて差し直します。

!!! update "UbuntuでSPIFFSの書き込みが失敗する"
    UbuntuのSPIFFSプラグインは、イメージを作成した（`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`）あと、書き込みを試さずに`SPIFFS Upload failed!`と表示することがあります。その場合は、データだけ一度Windows PCから書き込み（第3章）、その後はUbuntuを使い続けてください。

## ロボットのWiFiを設定する

1. **Tools → Serial Monitor**を**115200** baudで開きます。ファームウェアのバージョン、`SPIFFS mounted successfully`、`/config.yaml found; loaded OK`、`Setting up WiFi KAIA.AI; browse to http://192.168.4.1`が表示されるはずです。
2. PCのIPアドレスをコピーします（`I`は大文字です）。

    ```bash
    hostname -I
    ```

   ![WiFi設定の準備ができた状態（上）とPCのIPアドレス（下）。](yt:fHPyjVdTNg4@6:21)

    !!! note
        複数のアドレスが表示された場合（1つはDockerのものかもしれません）、`192.168.1.x`のような自宅ネットワークのアドレスを使ってください。

3. PCを**KAIA.AI**のWiFiネットワークに接続します。
4. `http://192.168.4.1`を開き、2.4 GHzの**SSID 2.4GHz**と**WiFi Password**を入力し、PCのIPアドレスを**Local PC IPv4**に貼り付けて、**Connect**をクリックします。

   ![Kaia.ai Robot Configuratorのページ。](yt:fHPyjVdTNg4@6:51)

5. PCを自宅のWiFiに接続し直します。
6. Serial Monitorにロボットが`Connecting to WiFi ...`と表示します。そのまま進まない場合は、**EN**（リセット）を押してください。接続すると`/network.yaml`を読み込み、ボードとLiDARのモデルを表示し、PCのIPアドレスを含む`Connecting to Micro-ROS agent 192.168.1.139 ...`を繰り返し表示します。ROS2はまだ動いていないので、これで正常です。

   ![ロボットがWiFiネットワークに接続する。](yt:fHPyjVdTNg4@7:28)

## Docker Engineをインストールする

1. Dockerの[Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)のページを開きます。
2. **Install using the apt repository**の手順1（*Set up Docker's apt repository*）をコピーし、ターミナルで実行します。内容は更新されるので、Dockerのページからコピーしてください。

   ![Dockerのページから手順1をコピーする。](yt:fHPyjVdTNg4@7:51)

3. 手順2（*Install the Docker packages*）を実行します。動画の時点では次のとおりでした。

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Dockerのパッケージをインストールする。](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. テストします。**Hello from Docker!**と表示されるはずです。

    ```bash
    sudo docker run hello-world
    ```

   ![Dockerがインストールされた。](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    この章の`docker`コマンドはすべて`sudo`で始まります。`sudo`を不要にするには、Dockerの[Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/)を参照してください。

## ロボットソフトウェアのイメージをダウンロードする

1. [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)の**Launch ROS2/Kaia.ai (Docker only)**を開いておきます。その`# Ubuntu`の行が、以下のコマンドです。
2. イメージを取得します（数GBあります）。

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:ironを取得する。](yt:fHPyjVdTNg4@8:54)

## Terminatorをインストールする

**Terminator**を使うと、1つのウィンドウを、必要な3〜4個のシェルに分割できます。

1. インストールします。

    ```bash
    sudo apt install terminator
    ```

   ![Terminatorをインストールする。](yt:fHPyjVdTNg4@9:13)

2. **Terminator**をFavoritesに追加して起動します。
3. **Ctrl+Shift+O**を押して（または右クリックして**Split Horizontally**を選んで）、2つのペインに分割します。

   ![Ctrl+Shift+Oでウィンドウを分割する。](yt:fHPyjVdTNg4@9:37)

## ロボットソフトウェアを起動する

1. **上**のペインで、コンテナを起動します（第3章の`docker run`のUbuntu版です）。

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Windowsとの違い：

   - `-v ~/maps:/root/maps`は、地図を`c:\maps`ではなく`~/maps`に保存します。
   - `-p 8888:8888/udp`はロボットのmicro-ROSエージェントのポートです。`-p 4430:4430/tcp`はWindowsと同じ追加のポートです。
   - `-e DISPLAY`、`-e QT_X11_NO_MITSHM=1`、そして`/tmp/.X11-unix`と`${XAUTHORITY}`のボリュームによって、RVizがデスクトップに描画できるので、Xサーバーは不要です。

2. **下**のペインで、コンテナ内に2つ目のシェルを開きます。

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![両方のペインがコンテナのプロンプトroot@...:/ros_ws#になっている。](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## ロボットを立ち上げる

ここから先は、すべて第3章と同じです。

1. 上のペインで、立ち上げを開始します。

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROSエージェントがポート8888で起動する。](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. USBケーブルを抜き、LiDARを外していた場合は取り付けて、ロボットの電源を**ON**にします。

3. ロボットが接続すると、上のペインにテレメトリーが表示され、LiDARが回り始めます。

   ![ロボットが接続するとLiDARが回る。](yt:fHPyjVdTNg4@10:41)

    !!! note
        ときどき表示される`1 message(s) lost`や`RESULT_CRC_ERROR`の行は、WiFiのパケットが失われたもので、害はありません。絶えず流れ続けたりRVizが止まったりする場合は、付録Bの「CRCエラーや『message(s) lost』が頻繁に出る」を参照してください。

4. 下のペインで、キーボードによる遠隔操作を開始します。

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w**で前進、**x**で後退、**a**と**d**で左右に旋回、**space**で停止します。

   ![下のペインで遠隔操作する。](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## ロボットを表示する

1. 上のペインを右クリックして**Split Horizontally**を選び、コンテナのシェルをもう1つ開きます。

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. 表示用のlaunchファイルを起動します。

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![3つのペイン：立ち上げ、モニター、遠隔操作。](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RVizにLiDARのスキャンと、向きを示す赤い矢印が表示されます。遠隔操作のペインからロボットを動かし、スキャンが動くのを確認します。

   ![d、a、spaceで操縦中のRViz。](yt:fHPyjVdTNg4@11:44)

## 終了する

1. RVizを閉じます。
2. 各ペインで**Ctrl+C**を押します。
3. 上のペインで`exit`と入力します。`--rm`によってコンテナが削除され、ほかのシェルも終了します。Terminatorを閉じます。

   ![各ペインでCtrl+Cを押し、上のペインでexitする。](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

次回からは、コンテナを起動して`physical.launch.py`を実行し、ロボットの電源を入れるだけです。以降の章でWindowsの`docker run`が出てきたら、この章の`sudo docker run`を使ってください。

!!! tip "Ubuntuでの地図作成"
    コンテナ内の`/root/maps`に保存した地図は、PCの`~/maps`に保存されます。シミュレーションでは、`-p 4430:4430/tcp`を外します。

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## その他の方法

**Dockerを使わずにROS2を動かす。** Ubuntu 22.04では、[github.com/kaiaai/install](https://github.com/kaiaai/install)にある2つのスクリプトで、ROS2 IronとKaia.aiのパッケージをインストールできます。通常のユーザーで実行してください。`sudo`が必要なときにパスワードを求められます。

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

この章で`sudo docker exec -it makerspet bash`を実行している箇所では、代わりに普通のターミナルを開きます。

**ROS2 Jazzy。** Jazzyのイメージ`kaiaai/kaiaai:jazzy`は、Linuxでは`start_jazzy.sh`で起動します。

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Dockerを使わない場合は、Ubuntu 24.04で次を実行します。

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzyイメージ：--net=hostを使うときは必ず--ipc=hostも付ける"
    JazzyイメージはROS2のメッセージを共有メモリー経由で渡し、`start_jazzy.sh`は`--net=host`を使います。自分で`--net=host`付きの`docker run`を実行するときは、`--ipc=host`を追加してください。これがないと、コンテナ外（PC上や、別の`--net=host`コンテナ内）のROS2ノードは、そのコンテナのトピックは見えてもメッセージを受信できません。コンテナ内のノードとロボットは、どちらの場合でも動作します。

**Raspberry Piなど、ARM64のボード。** Dockerイメージはx86-64専用です。PiにUbuntu 22.04をインストールし、上のIron用スクリプト2つを実行してください（または、ROS2 Ironの公式のUbuntu .debインストール手順に従ってください）。Jazzyの場合は、Ubuntu 24.04とJazzy用スクリプト2つを使います。

**Windowsの仮想マシンでUbuntuを動かす。** WSL2が動かない場合は、Ubuntu 22.04の仮想マシン上でこの章の手順を進めることもできます。ただしおすすめはしません。私の経験では、仮想マシンではROS2の動作が遅くなります。ファームウェアの書き込みはWindowsから行い（第3章）、仮想マシンではROS2だけを動かすこともできます。
