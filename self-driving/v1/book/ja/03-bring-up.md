# 3. ファームウェアを書き込んでロボットを立ち上げる

動画（英語）：[Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

ファームウェアとその設定（「スケッチデータ」）をESP32に書き込み、ロボットをWiFiに接続して、PCでROS 2のソフトウェアを起動します。最後に、キーボードでホイールを動かし、LiDARのデータをリアルタイムで確認します。

組み立てたロボット（第1章）と、第2章のPCソフトウェアが必要です。所要時間は約30分です。

## ファームウェアを書き込む

この手順ではArduino IDE 2.xを使います。IDE 1.8.19の場合は、後述の[Arduino IDE 1.8.19を使う場合](#ide1-upload)を参照してください。違うのはメニューだけです。

1. `kaiaai-esp32`スケッチを開きます。IDEがライブラリーやボードの更新を勧めてきたら、**LATER**をクリックします。

   ![更新のポップアップを閉じる。更新はしない。](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. ボードの電源スイッチを**オフ**にしたまま、ESP32をUSBでPCに接続します。

   ![USBケーブルをESP32に差し込む。](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. ボードの選択欄で、**DOIT ESP32 DEVKIT V1**とCOMポート（動画では`COM3`）を選びます。

   ![ボードとCOMポートを選ぶ。](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. **Upload**（右向きの矢印）をクリックします。初回のコンパイルには時間がかかります。
5. 出力に`Connecting....`と表示されたら、**BOOT**を3〜5秒押し続けて、ESP32をダウンロードモードにします。

   <div class="pair" markdown="1">
   ![書き込みが接続を開始したら…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…ここでBOOTを3〜5秒押す。](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "動画の収録後に変わった点"
    ESP32ボードによっては、BOOTを押す必要がありません。押さずに書き込みが成功すれば、それで問題ありません。`Failed to connect to ESP32: No serial data received`で失敗する場合は、もう一度実行し、`Connecting...`が表示されたらすぐにBOOTを押してください。

6. 書き込みが成功したことを確認します。出力の最後に`Hash of data verified.`と`Hard resetting via RTS pin...`が表示されます。

   ![ファームウェアの書き込みに成功した。](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. **Tools → Serial Monitor**を**115200 baud**で開き、ESP32の**EN**（リセット）ボタンを押します。

   ![ESP32のリセット（EN）ボタンを押す。](frames/press_esp32_reset.jpg)

8. ESP32が起動し、予想どおりスケッチデータを要求します。

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32がスケッチデータを要求している。](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## スケッチデータを書き込む

スケッチデータは、ロボットの設定ファイル`config.yaml`とWiFi設定用のWebページです。フラッシュメモリーの別の領域（SPIFFS）に置かれるので、別に書き込みます。

1. **Serial Monitorを閉じます。** 開いたままだとCOMポートがふさがり、書き込みが失敗します。
2. **Sketch → Show Sketch Folder**を開き、`data`フォルダーに入ります。ファームウェアが電源投入時に読み込む`config.yaml`、ほかのハードウェア用の設定ファイル、`favicon.png`、`index.html`が入っています。

   ![dataフォルダー。](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. `config_mini_bdc_30p.yaml`（BDC-30Pボード付きBLD-120MM-PACK用の設定）**以外**の`.yaml`ファイルをすべて削除します。`favicon.png`と`index.html`は残します。
4. `config_mini_bdc_30p.yaml`の名前を`config.yaml`に変更します。このファイルで、ESP32のピン、モーター、LiDARの機種を設定します。

   <div class="pair" markdown="1">
   ![BDC-30Pの設定だけを残し…](yt:tKfVU1n5TjA@1:44)
   ![…名前をconfig.yamlに変更する。](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. コードのウィンドウ内をクリックし、**Ctrl+Shift+P**を押して`Upload`と入力し、**Upload SPIFFS to Pico/ESP8266/ESP32**をクリックします。`Connecting....`と表示されたら、**BOOT**を3〜5秒押し続けます。

   ![Upload SPIFFS to Pico/ESP8266/ESP32を選ぶ。](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   書き込みが成功したことを確認します。IDEに**SPIFFS upload completed!**と表示されます。

   ![スケッチデータの書き込みが完了した。](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. すぐに`ERROR: No port specified, check IDE menus.`で失敗する場合は、IDEを再起動してもう一度実行します。これはよく起こります。

   ![SPIFFSの書き込みでよく出るエラー。](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "それでもスケッチデータの書き込みに失敗する場合"
    - `Could not open COM3, the port doesn't exist`：Serial Monitorを閉じ、USBケーブルを確認して、もう一度実行します。
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`：`data`内のファイル名が30文字を超えています。
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`：IDEで選んだボードが違います。

    詳しくは付録Bを参照してください。

7. SPIFFS Uploadの出力タブを閉じ、Serial Monitorを開き直して**EN**を押します。ESP32が`config.yaml`を読み込み、WiFi設定モードに入ります。

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![設定を読み込み、WiFi設定の準備ができた。](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Arduino IDE 1.8.19を使う場合 {: #ide1-upload }

IDE 2.xを使う場合は、この節は飛ばしてください。IDE 1.8.19では、上の2つの節の代わりに次の手順に従います。

### ファームウェアを書き込む

1. `kaiaai-esp32`スケッチを開きます。IDEがライブラリーやボードの更新を勧めてきたら、断ります。
2. ボードの電源スイッチを**オフ**にしたまま、ESP32をUSBでPCに接続します。

   ![USBケーブルをESP32に差し込む。](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module**を選びます。

   ![ESP32 Dev Moduleを選ぶ。](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. **Tools → Port**でCOMポートを選びます。
5. **Upload**（右向きの矢印）をクリックします。初回のコンパイルには時間がかかります。
6. 出力に`Connecting....`と表示されたら、**BOOT**を3〜5秒押し続けます。

   ![ここでBOOTを3〜5秒押す。](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "動画の収録後に変わった点"
    ESP32ボードによっては、BOOTを押す必要がありません。押さずに書き込みが成功すれば、それで問題ありません。`Failed to connect to ESP32: No serial data received`で失敗する場合は、もう一度実行し、`Connecting...`が表示されたらすぐにBOOTを押してください。

7. 書き込みが終わるのを待ち、成功したことを確認します。出力の最後に`Hash of data verified.`と`Hard resetting via RTS pin...`が表示されます。

   ![IDE 1.8.19でファームウェアを書き込んでいるところ。](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. **Tools → Serial Monitor**を開き、ボーレートを**115200**にします。
9. ESP32の**EN**（リセット）ボタンを押します。

   ![ESP32のリセット（EN）ボタンを押す。](frames/press_esp32_reset.jpg)

10. ESP32が新しいファームウェアで起動し、スケッチデータを要求することを確認します。

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32が新しいファームウェアで起動した。](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### スケッチデータを書き込む

1. **Serial Monitorを閉じます。** 開いている間はCOMポートがふさがり、スケッチデータの書き込みが失敗します。
2. **Sketch → Show Sketch Folder**を開き、`data`フォルダーに入ります。
3. `config_mini_bdc_30p.yaml`**以外**の`.yaml`ファイルをすべて削除します。`favicon.png`と`index.html`は残します。
4. `config_mini_bdc_30p.yaml`の名前を`config.yaml`に変更します。

   ![名前をconfig.yamlに変更する。](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. **Tools → ESP32 Sketch Data Upload**を実行します。

   ![Tools → ESP32 Sketch Data Upload。](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. 出力に`Connecting....`と表示されたら、**BOOT**を3〜5秒押し続けます。

   <div class="pair" markdown="1">
   ![出力にConnecting…と表示されたら…](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…ここでBOOTを3〜5秒押す。](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. 書き込みが成功したことを確認します。ステータスバーに**SPIFFS Image Uploaded**と表示され、出力の最後に`Hash of data verified.`と`Hard resetting via RTS pin...`が表示されます。

   ![スケッチデータの書き込みに成功した。](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "スケッチデータの書き込みに失敗する場合"
    - `Could not open COM3, the port doesn't exist`：Serial Monitorを閉じ、USBケーブルを確認して、もう一度実行します。
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`：`data`内のファイル名が30文字を超えています。
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`：IDEで選んだボードが違います。

    詳しくは付録Bを参照してください。

8. **Tools → Serial Monitor**を開き直します。
9. ESP32の**EN**（リセット）ボタンを押します。
10. ESP32が`config.yaml`を読み込み、WiFi設定モードに入ることを確認します。

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32が起動し、config.yamlを読み込んだ。](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## ロボットのWiFiを設定する

設定モード（APモード）では、ESP32が自分のアクセスポイント`KAIA.AI`を作ります。そこに接続し、Webページでロボットに、WiFiの名前とパスワード、ROS 2のソフトウェアが動くPCのIPアドレスを伝えます。

1. APモードでは、ESP32の青い動作LEDが**点灯したまま**になります。

   ![動作LEDが点灯したまま：APモード。](yt:tKfVU1n5TjA@4:04)

   | 動作LED | ロボットの状態 |
   |---|---|
   | 点灯したまま | APモード。WiFiの設定を待っている |
   | ゆっくり点滅（1秒に1回） | WiFiに接続中 |
   | とてもゆっくり点滅（20秒に1回） | WiFiに接続済み。ROS 2のPCに接続中 |
   | 速い点滅 | ROS 2のPCに接続済み |

2. PCで、PowerShellまたは`cmd.exe`を開いて次を実行します。

    ```
    ipconfig
    ```

3. **Wireless LAN adapter Wi-Fi**の下にある**IPv4 Address**（動画では`192.168.1.113`）を控えます。VMwareなどの仮想アダプターのものではありません。

   ![Wi-FiアダプターのIPv4 Addressを控える。](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. PCを、パスワードなしの**KAIA.AI**ネットワークに接続します。

   ![KAIA.AIに接続する。](yt:tKfVU1n5TjA@4:34)

5. ブラウザーで`http://192.168.4.1`を開くと、**Kaia.ai Robot Configurator**が表示されます。

   ![Kaia.ai Robot Configurator。](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. **SSID 2.4GHz**にWiFiの名前を、**WiFi Password**にそのパスワードを入力します。
7. **Local PC IPv4**に手順3で控えたPCのIPv4アドレスを入力し、**Connect**をクリックします。

   ![WiFiとPCのIPを入力してConnectをクリックする。](yt:tKfVU1n5TjA@5:06)

!!! warning "2.4 GHzのWiFiのみ"
    ESP32は5 GHzを使えません。ルーターのネットワーク名が周波数帯ごとに分かれている場合は、2.4 GHzのほうを入力してください（動画では`NETGEAR48_5G`ではなく`NETGEAR48`）。

8. ページに**Connecting to WiFi...**と、保存された設定が表示されます（`dest_port 8888`は、ロボットがPCに接続するときのポートです）。ロボットは設定を`/network.yaml`に保存して再起動し、WiFiに接続します。

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![ロボットが再起動し、WiFiに接続した。](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. 先に進む前に、PCがいつものWiFiに再接続されていることを確認します。

!!! note "PCのIPアドレスが変わった場合"
    たとえばルーターを再起動した後などは、ロボットはWiFiに接続できてもPCを見つけられません。ロボットのWiFi設定をリセットし（この章の最後を参照）、新しいアドレスを入力してください。

## PCでロボットのソフトウェアを起動する

1. Docker Desktopが動いていることを確認します。

   ![Docker Desktopが動いている必要がある。](yt:tKfVU1n5TjA@5:30)

2. Xサーバーが動いていることを確認します。Xサーバーは、ロボットソフトウェアのウィンドウ（RViz）をデスクトップに表示します。動画ではVcXsrvをXLaunchで起動しています。**Display number**を`0`にし、**Next**を押して**Finish**まで進みます。

   ![XLaunchでDisplay numberを0にする。](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Windows PowerShellを開き、ロボットソフトウェアのコンテナを起動します。

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:ironコンテナを起動する。](yt:tKfVU1n5TjA@5:54)

   プロンプトが`root@6028bbee19de:/ros_ws#`のような表示に変わります。これはコンテナ内のLinuxシェルです。ロボットはポート8888/udpでPCと通信するので、`dest_port 8888`になっています。

!!! tip "docker runが失敗する場合"
    - `error during connect: ... dockerDesktopLinuxEngine ...`：Docker Desktopを起動します。
    - `Conflict. The container name "/makerspet" is already in use`：前回のセッションのコンテナがまだ動いています。`docker container stop makerspet`を実行して、もう一度実行します。次からは、ウィンドウを閉じるのではなく、各シェルを`exit`で終了してください。
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`：PCを再起動します。

## ロボットを立ち上げてモーターをテストする

1. ArduinoのSerial Monitorを開き、ロボットのメッセージを確認できるようにします。
2. ホイールが自由に回るように、ロボットを小さな箱などの台の上に載せます。

   ![ホイールを浮かせた状態。](yt:tKfVU1n5TjA@6:10)

3. 電源スイッチを**オン**にして、**EN**を押します。ロボットはWiFiに接続し、PCへの接続を試みます（`Connecting to Micro-ROS agent 192.168.1.113 ...`）。WiFiの接続に失敗したら、もう一度**EN**を押します。
4. コンテナのシェルで次を実行します。

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![実機ロボット用のlaunchを実行する。](yt:tKfVU1n5TjA@6:26)

5. ロボットが接続し、Serial Monitorに状態が定期的に表示されます。

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![ロボットがSerial Monitorに状態を表示している。](frames/telem_robot_status.jpg)

6. 動作LEDが速く点滅するようになります。

!!! tip "状態の行を読む"
    `Telem`には、LiDARの回転速度、ホイールの回転速度、電池電圧、WiFiの電波強度（RSSI）が表示されます。**LiDAR RPMが0であってはいけません。** `0.00`のままの場合は、LiDARの配線と、`config.yaml`がお使いのLiDAR（既定ではLD14P）に合っているかを確認してください。

!!! update "動画の収録後に変わった点：ウイルス対策ソフト"
    ウイルス対策ソフトが、ロボットからPCへの接続をブロックすることがあります。私のAvastは2025年12月からこれらのポートをブロックするようになりました。ロボットがWiFiには接続するのにPCにいつまでも接続しない場合は、ウイルス対策ソフトを無効にしてみてください。

!!! tip "WiFiには接続したが、PCに接続しない場合"
    `Connecting to Micro-ROS agent ...`が`success`なしで繰り返される場合：

    - コンテナで`physical.launch.py`が動いていることを確認します。
    - ロボットとPCが同じネットワークにあり、そのネットワークが機器どうしの通信をブロックしていない（「クライアント分離」）ことを確認します。カフェ、レストラン、大学のネットワークではよくブロックされています。
    - PCのIPアドレスが変わっていないことを確認します。
    - PCがローカルからの着信接続を受け付けていて、ウイルス対策ソフトがそれをブロックしていないことを確認します（上の囲みを参照）。

    詳しくは付録Bを参照してください。

7. Windows Terminalで**Alt+Shift+-**を押し、ウィンドウを上下に分割して2つ目のPowerShellのペインを開きます。
8. そのペイン内をクリックし、実行中のコンテナで別のシェルを開きます。

    ```
    docker exec -it makerspet bash
    ```

9. 遠隔操作（テレオペ）アプリを実行します。

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![コンテナ内の2つ目のシェルでteleop_keyboardを実行する。](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "応用：コマンド履歴"
    コンテナのシェルで**上**矢印キーと**下**矢印キーを押すと、よく使うロボットのコマンドを順に呼び出せます。これらは、Dockerイメージのビルド時にbashの履歴に登録してあります。

10. 遠隔操作のペインを選択した状態で、ホイールを動かします。
    - **w**を繰り返し押して、前進の速度を最大まで上げます。Serial Monitorでホイールの回転数が上がるのを確認します。
    - **x**を何回か押して、減速してから後退させます。
    - **space**を押して止め、**d**で右に旋回させます。
    - **space**を押して止め、**a**で左に旋回させます。
    - **space**を押して止めます。

    ![最高速度で回るホイール。](yt:tKfVU1n5TjA@7:12)

両方のホイールが正しい向きに回れば、モーターは正常です。回らないホイール、逆向きに回るホイール、全速でしか回らないホイールがある場合は、付録Bを参照してください。

## LiDARを確認する

1. 電源を切り、USBケーブルを抜きます。
2. **M3六角穴付きボタンボルト**で、LiDARをLiDAR用支柱に取り付け直します。

   ![LiDARを取り付け直す。](yt:tKfVU1n5TjA@7:48)

3. PowerShellのペイン内をクリックし、**Alt+Shift+-**を押して分割します。ペインが違う場所に開いたら、そこで`exit`と入力してやり直します。
4. コンテナで別のシェルを開き、LiDARの表示を起動します。

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![3つ目のシェルでRVizを開く。](yt:tKfVU1n5TjA@8:14)

   空のRVizウィンドウが開きます。

5. ロボットの電源を入れます。RVizの白い点はLiDARが見ているもので、赤い矢印はロボットが向いている方向を示します。

   ![RVizに表示されたリアルタイムのLiDARスキャン。](yt:tKfVU1n5TjA@8:41)

!!! warning "RVizが開かない場合"
    `could not connect to display host.docker.internal:0.0`は、Xサーバーが動いていないことを意味します。Xサーバーを（ディスプレイ番号0で）起動し、コマンドを実行し直してください。

!!! note
    WiFi経由では、`message(s) lost`や`RESULT_CRC_ERROR`の行がときどき出るのは正常です。これを減らすには、ロボットのWiFiの電波を強くし、ロボットを動かしている間はネットワークを混雑させないようにします。たとえば、同じWiFiにつながった別のPCやスマートフォンで動画をストリーミングしないでください。

## 終了する

1. ロボットの電源を切ります。
2. 各シェルで**Ctrl+C**を押します。
3. 各シェルで`exit`と入力します。`docker run`のシェルを終了するとコンテナが停止し、`--rm`によってコンテナが削除されるので、次回も同じ名前を使えます。

次は、家の地図を作り、ロボットに障害物を避けながら自分で走らせます。

## ロボットのWiFi設定をリセットする

WiFiネットワークやPCのIPアドレスを変更するには、次のようにします。

1. ESP32に電源を入れます（USBまたは電池）。
2. **EN**を押し、1秒以内に**BOOT**を押し続けます。LEDがとても速く点滅します。
3. LEDが点灯したままになるまで押し続けます。
4. **BOOT**を離します。ESP32がAPモードで再起動するので、上と同じようにWiFiを設定し直します。

<div class="pair" markdown="1">
![ENを押してからBOOTを押し続ける。](yt:tKfVU1n5TjA@9:16)
![BOOTを離す：WiFi設定モード。](yt:tKfVU1n5TjA@9:24)
</div>

詳しい説明とトラブルシューティング：
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)と付録B。
