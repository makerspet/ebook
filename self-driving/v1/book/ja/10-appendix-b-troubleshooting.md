# 付録 B. トラブルシューティングとFAQ

よくある問題を症状別にまとめました。最新版は[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)にあります。

手がかりは2か所で探します。

- **ESP32。** USBで接続し、ArduinoのSerial Monitorを115200 baudで開いて、EN（リセット）を押します。ファームウェアが設定、接続の進み具合、テレメトリーを表示します（B.9を参照）。
- **ROS2。** ROS2を起動したシェルの出力を読みます。

## B.1 助けを求める

この付録で解決しない場合は、次の場所で質問してください。

- サポートフォーラム：[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- [Maker's PetのDiscordサーバー](https://discord.gg/3y2JKz5T25)

質問には、Serial Monitorの出力、ROS2の出力全体、実行した`docker run`コマンドそのもの、使っているシステム（WSLを使ったWindows、Ubuntu、仮想マシン）、配線の写真を添えてください。ナビゲーションの問題なら、RVizとターミナルの画面録画と、ロボットをスマートフォンで撮った動画も加えてください。

## B.2 電源と電池

### 電池をつないだのに電源が入らない

- ボードのON/OFFスイッチを確認します。
- 電池の線が正しいネジ式端子台に入っていて、しっかり接触しているか確認します。ボードの電源端子で電圧を測ります。
- 極性を確認します。**極性を逆にするとボードが焼損します。**
- ホルダーの中で電池を少し動かしてみます。電池を1本ずつ測り、ホルダーの端子の電圧も測ります。
- スイッチをONにしたときに、ESP32の電源LEDが点灯するか確認します。

### 単3電池6本の代わりに18650リチウムイオン電池を使えますか？

BDC-30Pボードはアルカリ電池向けに設計されていて、充電式セル用の**保護回路はボード上にありません**。それでも使う場合、120 mmのベースには2セルの18650ホルダーが収まります。

- **保護回路付き**（短絡、過電流、過充電、過放電などの保護）のセルを直列で使ってください。
- 充電するときはセルを取り出し、自分の充電器で充電してください。
- ロボットは連続で約3 A、ピークで約5 Aまで電流を流します。通常の消費電流はずっと少なくなります（[消費電力](#power-consumption)を参照）。

後ろの支柱をベースの外側の予備穴に取り付け、電池の後ろに電池ホルダー用ストッパーをM3皿ネジ2本で固定し、後ろの支柱の位置に合った幅の広いLiDARスカートを使います。

!!! warning
    充電式電池の使用は自己責任でお願いします。

!!! tip
    18650ホルダーがLiDAR用支柱に当たる場合は、第1章の18650改造の写真と見比べて組み立てを確認してください。後ろの支柱はベースの外側の予備穴に取り付けます。

### モーターを駆動するのに必要な電池電圧は？（Vbat、Vmot、JP2）

ボードは電池電圧（Vbat）をモーター電圧（Vmot）まで**昇圧**します。約2 Vの余裕が必要です。

- Vmotが12 V（JP2を閉じた状態、既定）の場合、Vbatは約6〜10 Vにする必要があります。3S LiPo（11.1 V）では安定して動きません。2Sパック（約7.4 V）を使ってください。
- Vmotが24 V（JP2を開いた状態）の場合、Vbatは約6〜21 Vにできます。

JP2はVmotの出力を選ぶもので、電池の電圧をそのままモーターに流すものではありません。

### 消費電力 {: #power-consumption }

9 Vの電池、WiFiでROS2のPCに接続したESP32（USBは外した状態）、動作中のLDROBOT LD14P LiDAR、12 VのN20モーター2個、ファームウェア0.8.0-ironで測定しました。

| 状態 | 電池の電流 |
|---|---|
| 両方のモーターが停止 | 約240 mA |
| 両方のモーターが全速、無負荷で回転 | 約430〜450 mA |

## B.3 モーターとエンコーダー

### モーターが回らない、または動きがおかしい

まず機構と配線から確認します。

- ボードの支柱のタブがモーターに触れていないことを確認します（図を参照）。動きを妨げられたモーターは焼損することがあります。
- スイッチがONで、電池が接続されていて新しいことを確認します。
- **モーターの接続を再確認します。** いちばん多い原因です。
    - モーターのコネクターハウジングが上にずれて、ピンから外れることがあります。奥までしっかり押し戻してください。
    - モーターの線が正しいネジ式端子台に入っていることを確認します。
    - ネジ式端子台の線が切れたり、接触不良を起こしたりすることがあります。確実に接続するには第1章に従ってください。
- 各モーターの緑のLEDを確認します。消えている場合、エンコーダーに電源が来ていません。電池、スイッチ、ケーブルの両端の接続を確認してください。
- ギアボックスにごみが入らないようにします。ギアが固着してモーターが焼損することがあります。
- モーターのネジを締めすぎないでください。プラスチック（ベースを含む）が曲がると、ギアやエンコーダーディスクに当たり、モーターが焼損することがあります。
- 磁石をそっと回して、モーターの軸を回してみます。軽く回るはずです。回らない場合は、モーターかギアボックスが詰まっている可能性があります。
- エンコーダーのセンサーが曲がっていると、エンコーダーホイールに触れることがあります。元の位置に曲げ戻し、磁石が軽く回ることを確認します。

![支柱のタブがモーターに触れてはいけない（この写真では触れている）。](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

次にテストします。ROS2で遠隔操作を開始し、**W**を押してモーターを前に回します。

### モーターがまったく動かない

- エンコーダーの磁石をケーブルがふさいでいないか確認します。
- どちらのモーターも機械的に止まっていないか確認します。
- M1とM2の線がボードにしっかり接続されているか確認します。
- 電池が新しいか確認します。

### 片方のモーターは動くが、もう片方が動かない

2つのモーターを入れ替えます（第1章を参照）。問題がモーターと一緒に移動すれば、モーターかそのケーブルが原因です。同じ側に残るなら、その側のボードの接続を確認してください。

### 指令に関係なく、モーターが一方向に全速で回る

前進、後退、停止のどれでも同じ結果になります。

- そのモーターのENCAとENCBのエンコーダー線を入れ替えます。
- 両方のエンコーダー線が確実に接続されているか確認します。

### モーターが全速でしか回らないが、回転方向は変わる

エンコーダー線のどれかが、ボード側かモーター側で接触不良を起こしている可能性があります。

### 両方のモーターが一定の速度で回り、キーを何度押しても変わらない

たいていはモーターの配線が原因です。M+とM−、またはENCAとENCB（あるいは両方）を入れ替えてみてください（[フォーラム #63](https://github.com/makerspet/support/discussions/63)）。

### モーターが逆向きに回るが、それ以外は正しく反応する

そのモーターのENCAとENCBの線を入れ替え、さらにM1とM2の線を入れ替えます。

### モーターの回転がむらになる

- 線の接触が不安定でないか確認します。
- 他社製のモーター（Maker's Pet製以外）では、`config.yaml`のモーターのPID係数を調整する必要があるかもしれません。

### モーターの速度が急に変わる

モーターのエンコーダーボードのはんだ付けを確認し、緩んだ部品があればはんだ付けし直します。

![N20エンコーダーボード上の、はんだ付け不良のホールセンサー。](yt:jNF1pKFe9b8@0:02)

### 電源投入時、WiFiに接続する前にモーターが全速で回る

ESP32のモータードライバー用GPIOの中には、起動時やリセット時にフローティングになったりHIGHになったりするものがあり、ファームウェアが制御を始めるまでモーターが全速で回ります。配線の不具合ではありません。`setup()`の最初で`digitalWrite(pin, LOW);`を実行して、それらのピンをLOWにしてください。

### モーターが回らない、速度が変わらない、止まらない（外付けのモータードライバー）

別のモータードライバーボードを使う場合、ファームウェアはドライバーのIN1/IN2入力をPWMで駆動します。TB6612FNG、DRV8871、DRV8833、DRV8835、L298Nはどれも使えます。必要なことは2つです。

1. **ドライバーのイネーブルピンをHIGHにしておきます。** そうしないとモーターは動きません。TB6612FNGではPWMA、PWMB、STBYを、L298NではENAとENBを（ボード上のジャンパーか5 Vで）HIGHにします。配線でHIGHにするか、`setup()`の先頭に`digitalWrite(PWMA, HIGH);`などを追加してください。
2. **`config.yaml`でドライバーの種類を設定し**（これらのドライバーでは`IN1_IN2`）、各モーターのGPIOを割り当てます。ホイールが逆に回ったり止まらなかったりする場合は、そのモーターの`in1`/`in2`、またはエンコーダーの`a`/`b`を入れ替えてください。

[TB6612FNGの作例](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/)、下の回路図（[フォーラム #24](https://github.com/makerspet/support/discussions/24)）、[設定ファイルのリファレンス](https://blog.kaia.ai/kaiaai-configuration-file)を参照してください。GPIOは、ESP32の制約の範囲内で自由に選べます（[ESP32](https://makerspet.com/blog/esp32-gpio-limitations/)、[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)）。このように配線したL298Nは、ファームウェアと`config.yaml`を変更せずに動作します（[フォーラム #77](https://github.com/makerspet/support/discussions/77)）。

![30ピンESP32へのTB6612FNGの配線。GPIO番号は一例。フォーラム #24より。](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### コントローラー内蔵のBLDCモーター（ESCタイプ、FG出力）を使う

5線式の「ESCタイプ」BLDCモーターはドライバーを内蔵しているので、外付けのESCは不要です。`config.yaml`で`motor.driver.type: PWM_CW`と`motor.encoder.type: FG`を設定し、左右それぞれのFG、PWM、CWのGPIOを割り当てます。

- FGは速度だけを出力し、方向は出力しません。方向はCW/CCW入力に従います。
- PIDには約1000 PPRが必要です。FG信号のPPRが低いと、低速での制御がぎくしゃくします。

!!! warning
    BLDCモーターのPWM入力とCW入力は、内部で12 Vや24 Vにプルアップされていることがあり、ESP32を壊します。ロジックレベル変換器を使ってください。

### ホイールエンコーダーの代わりにIMU（BNO055、MPU6050）を使えますか？

使えません。IMUは標準ではサポートしておらず、モーターのPIDがRPMを制御するにはエンコーダーが必要です。オドメトリーなしで地図作成とナビゲーションを行うことはできますが（`navigation.yaml`のオプション）、エンコーダーなしではできません。IMUのデータを送ることは可能ですが簡単ではありません。WiFi/UDPのリンクでは、高レートのIMUパケットの一部が失われます。

## B.4 Arduino IDE：コンパイルと書き込み

### コンパイルが「This code runs on ESP32」で失敗する

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

**Tools → Board → ESP32 Arduino**でボードを選んでください（通常はESP32 Dev Module）。ESP32 Arduinoが一覧にない場合は、EspressifのESP32ボードパッケージを追加します（第2章と第8章）。

### ESP32ボードパッケージはどのバージョンを使えばいいですか？

**2.0.17**を使ってください。

- 2.0.15は使わないでください。HardwareSerialが壊れていて、LiDARがデータを返しません。2.0.16以降を使います。
- 3.xも使わないでください。`ledcAttachPin`と`ledcSetup`が削除されているので、ファームウェアがコンパイルできません。

### 「use of deleted function MotorController()」または「ledcAttachPin was not declared」

Arduino IDE 2.xのLibrary Managerは、ファームウェアのMotorControllerとPIDのライブラリを、同じ名前の別のライブラリに黙って置き換えることがあります。ファームウェアのライブラリをArduinoのlibrariesフォルダーにコピーし直し、名前を変えてください（たとえば`MotorController_kaia`）。

スケッチの`#include`の行は変える必要はありません。Arduinoはライブラリをフォルダー名ではなくヘッダーファイルで探すからです。あるいは、Arduino IDEを一からインストールし直し、サードパーティのライブラリは一切インストールせずに、ファームウェアに同梱されているものだけを使ってください。

### 書き込みが「Failed to connect to ESP32: No serial data received」で失敗する

書き込みが`Connecting......`で止まります。

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

もう一度書き込み、`Connecting...`が表示されたらすぐに、ESP32の**BOOT**ボタンを3〜5秒押し続けてから離します。スケッチデータ（SPIFFS）の書き込みでも同じです。BOOTがまったく不要なボードもあります。

### Ubuntuで書き込みが失敗する：「No module named 'serial'」

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

pyserialをインストールします（第8章）。

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDEがESP32のCOMポートを検出しない

- ESP32に電源が入っていて、電源LEDが点灯していることを確認します。
- 別のUSBケーブルを試します。データ線のない**充電専用**のケーブルもあります。
- ESP32のUSBシリアル変換チップが故障していることがあります。そのESP32を別のPCで、また別のESP32を自分のPCで試してください。

### SPIFFSの書き込みが失敗する：「No port specified」または「Could not open COM3」

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Arduino IDEを再起動して、もう一度試します。

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Serial Monitorを閉じます。** これがいちばん多い原因で、Serial Monitorがポートを使ったままになっています。
- ESP32が接続されていて、そのUSBシリアルポートが動作していることを確認します。
- 別のPCか、別のESP32を試します。

### SPIFFSの書き込みが失敗する：「SPIFFS_write error(-10010)」

```
SPIFFS_write error(-10010): unknown
error adding file!
```

スケッチの`data`フォルダーにあるファイルの名前が長すぎます。ファイル名は30文字以内にしてください。

### SPIFFSの書き込みが失敗する：「This chip is ESP32-S3 not ESP32」

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Arduino IDEで正しいボードを選んでください。

### Arduino IDE 2.xにSPIFFSの書き込みコマンドが表示されない

Arduino IDE 2.xには、別途SPIFFS書き込み用のプラグインが必要です（第2章）。プラグインの`.arduinoIDE`フォルダーの中身をすべて`C:\Users\<your user name>\.arduinoIDE\plugins\`にコピーし、IDEを再起動します。それでもコマンドが表示されない場合は、2.xと並べてArduino IDE 1.8.19とそのSPIFFSプラグインをインストールしてください（[フォーラム #87](https://github.com/makerspet/support/discussions/87)）。

### UbuntuでSPIFFSの書き込みが理由なく失敗する

プラグインはイメージを作成しますが、書き込みを試していないように見え、失敗します。

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

代わりにWindows PCからスケッチデータを書き込んでください。ある組み立て経験者の環境では、Ubuntu 24.04上のArduino IDE 1.8.19で毎回この問題が起き、Windows上のArduino IDE 2.xでは成功しました（[フォーラム #70](https://github.com/makerspet/support/discussions/70)）。

### Serial Monitorに意味不明な文字が表示される

- Serial Monitorを115200 baudに設定します。
- ESP32のEN（リセット）ボタンを押します。ファームウェアの書き込み直後には、よく意味不明な文字が表示されます。

### どのESP32ボードがサポートされていますか？

ESP32、ESP32-S3、ESP32-Eです。それぞれに対応する設定ファイルが、ファームウェアの[dataフォルダー](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data)にあります。キットのボードは既定の[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)を使います。

!!! warning
    通常のESP32でESP32-S3用の設定を使う（またはその逆）と、ボードが起動するたびにWiFi設定（AP）モードに入ってしまうことがあります。設定ごとにリセットボタンのGPIOが異なるため、ボタンが押しっぱなしに見えるのです。

## B.5 WiFiとROS2のPCへの接続

### ESP32の動作LEDの意味

| LED | 意味 |
|---|---|
| 点灯したまま | APモード：ESP32が設定用に自分の`KAIA.AI` WiFiアクセスポイントを動かしている |
| ゆっくり点滅（1秒に1回） | WiFiに接続中 |
| とてもゆっくり点滅（20秒に1回） | WiFiに接続済み、ROS2のPCに接続中 |
| 速く点滅 | ROS2のPCに接続済み |

### WiFi設定をリセットする方法

WiFiの名前とパスワード、またはPCのIPアドレスを入力し直すには、次のようにします。

1. ESP32に電源を入れます（USBまたは電池）。
2. ESP32のリセット（EN）ボタンを押します。
3. 1秒以内にBOOTを押し続けます。LEDがとても速く点滅します。
4. LEDが点灯したままになるまで、BOOTを押し続けます。
5. BOOTを離します。ESP32がAP（WiFi設定）モードで再起動します。
6. スマートフォンかPCを`KAIA.AI`のWiFiに接続し、`http://192.168.4.1`を開いて設定を入力し、**Connect**をクリックします。Connectで設定が保存され、ESP32が再起動します。保存ボタンはありません。

!!! tip
    `KAIA.AI`に接続している間は、ESP32に保存された内容を`http://192.168.4.1/network.yaml`（WiFi設定）と`http://192.168.4.1/config.yaml`（ボードの設定）で確認できます（[フォーラム #93](https://github.com/makerspet/support/discussions/93)）。

### ESP32がWiFiに接続しない

- 入力したWiFiの名前とパスワードを確認します。
- WiFiは**2.4 GHz**である必要があります。ESP32は5 GHzに対応していません。
- ESP32のリセット（EN）ボタンを押します。WiFiが正しく設定されていれば、これで直ることがよくあります。
- ボードに合った`config.yaml`を書き込んだか確認します（次の項目を参照）。
- WiFi設定をリセットし（上記）、設定を入力し直します。

### ESP32が毎回WiFi設定を始める：「BOOT button pressed」

ESP32が自宅のWiFiにまったく接続しません。代わりに、起動するたびにSerial MonitorにBOOTボタンが押されたと表示され、ボタンに触れていないのに、ESP32が設定用の`KAIA.AI`アクセスポイントを始めます。

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

BOOTボタンはまず間違いなく正常です。スケッチデータに、ボードに合わない`config.yaml`が入っています。ファームウェアが対応するボードは、BOOTボタンにそれぞれ異なるGPIOピンを使います。別のボード用に書かれた設定は、自分のボードが使っていないピンを指していて、ファームウェアはそのピンをボタンが押されたままだと読み取ってしまいます。

直すには、ボードに合った設定をスケッチデータとして書き込みます（第3章）。キットのMaker's Pet BDC-30Pドライバーボードと、Maker's Pet ESP32-E 30ピンモジュールの組み合わせなら、既定の[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)です。

### ESP32がWiFiには接続するが、ROS2のPCに接続しない

Serial Monitorに`Connecting to Micro-ROS agent ...`が表示され続け、`success`になりません。

- `kaiaai/kaiaai:iron`のコンテナが動いていて、その中で`ros2 launch kaiaai_bringup physical.launch.py`を起動したことを確認します。
- ロボットとPCが同じローカルWiFiネットワークにつながっていることを確認します。
- カフェ、レストラン、大学のWiFiでは、端末同士の通信がブロックされていることがよくあります（「クライアント分離」）。スマートフォンのテザリングで試してください（[フォーラム #69](https://github.com/makerspet/support/discussions/69)）。
- PCのファイアウォールが、ローカルからの着信接続を許可していることを確認します。
- ウイルス対策ソフトを無効にしてみます（Avastは2025年12月からこれらのポートをブロックするようになりました）。
- PCのIPアドレスが変わっていないか確認します。変わっていたら、WiFi設定をリセットして新しいアドレスを入力します。

- 最後の手段として、`docker run`コマンドで、公開するポートをPCのIPv4アドレスにバインドします。ロボットにpingが通っていたWindowsユーザーは、これで解決しました（[フォーラム #93](https://github.com/makerspet/support/discussions/93)）。

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### CRCエラーや「message(s) lost」が頻繁に出る

ROS2の出力に`RESULT_CRC_ERROR`や`N message(s) lost`の行が頻繁に出る（そしてRVizが「queue full」で止まる）場合、ほとんどはWiFiのパケットが失われていることが原因で、LiDARの故障ではありません。

- ロボットとPCをWiFiルーターの近くに置きます。
- 専用の2.4 GHzネットワークを使い、ロボットの動作中はWiFiを大量に使わないようにします。動画のストリーミング、大きなダウンロード、クラウド同期（OneDriveなど）がその例です。
- PCのCPUやメモリーが不足していないか、電池が減っていないか確認します。
- ESP32のPCBアンテナの上下数センチメートルには、銅箔やほかのボードを近づけないようにし、アンテナ/USB側を外に向けます。ESP32をLiDARとメインボードの間に挟まないでください。アンテナがボードの端からはみ出すモジュールを選ぶのがおすすめです。
- 1台のロボットでだけ起きる場合は、正常に動くことがわかっているESP32を試します。送信性能が低いモジュールもあります（[フォーラム #47](https://github.com/makerspet/support/discussions/47)）。

### Serial MonitorにMicro-ROSのエラーが出る

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

ESP32のリセット（EN）ボタンを押します。

## B.6 PC上のDockerとROS2

### `docker run`や`docker pull`が失敗する：「error during connect」

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Dockerエンジンが動いていません。Docker Desktopを起動して、もう一度試します。

### `docker run`が失敗する：「Ports are not available」

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Windows PCを再起動します。

### `docker run`が失敗する：コンテナ名「/makerspet」がすでに使われている

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

前回の`makerspet`コンテナがまだ動いています。停止してから、もう一度`docker run`を実行します。

```
docker container stop makerspet
```

これを防ぐには、作業が終わったらPowerShellのウィンドウを閉じるだけにせず、コンテナのシェルをすべて終了してください。

### RVizなどのGUIが起動しない：「could not connect to display」

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Windowsでは、GUIを起動する前にXサーバーを起動してください。Ubuntuでは、Windows用ではなくUbuntu用の`docker run`コマンド（第8章）を使ったか確認してください。

### X11がどうしても動かない：代わりにVNCでGUIを表示する

VNCを使います（たとえばMacでXQuartzの代わりに）。イメージにはTigerVNCとXfceが入っています。コンテナとVNCサーバーを起動し、VNCビューアーで`localhost:5901`に接続します。

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Ctrl-Cを押してもROS2のコマンドが終了しない

コンテナ内の別のBashウィンドウで`ps -al`を実行してプロセスを一覧表示し、止まっている`ros2`と`python3`のプロセスをPID（ここでは334と272）を指定して`kill`します。

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### WindowsのWSL2のインストールが失敗する

Microsoftの[WSLのインストール手順](https://learn.microsoft.com/en-us/windows/wsl/install)と[WSLのトラブルシューティングのページ](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)に従ってください。最後の手段として、仮想マシンでUbuntuを動かす方法があります（付録A）。ただしROS2の動作は遅くなります。

### コンテナを再起動しても変更を残すには？

イメージから新しく作ったコンテナでは、古いコンテナの中で行った変更は失われます。実行中のコンテナをイメージにコミットしてください。PCの外にバックアップするには、自分のDocker Hubリポジトリにpushします。

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Jazzyのイメージでは、`kaiaai/kaiaai:jazzy`を使います。

!!! warning
    WiFiの認証情報などの秘密情報を含むイメージは、コミットしたり公開したりしないでください。


### 1台のPCで複数のロボットを動かす

いちばん簡単なのは、ロボットごとに1つのDockerコンテナを使い、それぞれに別の`--name`とホスト側のUDPポートを割り当てる方法です。各ロボットのWiFi設定で、そのポートを指定します。

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

トピックをきちんと名前空間で分けるには、Turtlebot3と同じように、`/ros_ws/src/makerspet_mini/config`にあるYAMLファイル（たとえば[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)）を編集します。Jazzyのイメージでは、コンテナごとに独自のネットワークを持つので、`--ipc=host`は不要です。

### ROS2側をRaspberry Pi（ARM64）で動かす

Dockerイメージはx86-64専用なので、Raspberry PiなどのARM64ボードでは、ROS2を直接インストールします。

1. PiにUbuntu 22.04をインストールします。
2. [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)でROS2 Ironをインストールします（またはROS2 Ironの公式のUbuntu用手順に従います）。
3. [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh)でKaia.aiのアドオンをインストールします。

ROS2 Jazzyの場合は、Ubuntu 24.04で[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)と[`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh)を使います。

!!! note
    キットのロボットにはRaspberry Piは載っていません。PiはPCの代わりになるだけです。

## B.7 LiDAR

LiDARが回るか、ESP32がそのデータを取り込んでいるか、データがROS2に届いているかを、順に確認します。

### LiDARが回らない

ロボットがROS2のPCに接続すると、LiDARが回り始めるはずです。回らない場合は、次を確認します。

- LiDARの配線を確認します。
- 使っているモデルが[対応LiDARモデルの一覧](https://github.com/kaiaai/kaiaai)にあるか確認します。
- ファームウェアとROS2の両方が、使っているモデルに合わせて設定されているか確認します（下記を参照）。どちらも既定はLDROBOT LD14Pです。

### ESP32がLiDARのデータを取り込んでいるか確認する

LiDARが回っている状態で、Serial Monitorのテレメトリーを見ます。**LiDAR RPMがゼロであってはいけません。**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00`は、ESP32がLiDARのデータを受け取っていないことを意味します。配線とモデルの設定を確認してください。

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    似たモデルでも互換性があるとは限りません。LDROBOT LD14（LD14Pではない）を使った組み立て経験者は、`LiDAR RPM 0.00`となりRVizにスキャンが表示されませんでしたが、LD14Pに替えたら直りました（[フォーラム #62](https://github.com/makerspet/support/discussions/62)）。

### LiDARのデータがROS2に届いているか確認する

RVizを起動します。

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

LiDARの点がリアルタイムで表示されるはずです。表示されない場合は、ROS2のターミナルの出力を読みます。

- 表示されたLiDARのモデル（`LDS model ...`）を確認します。自分のモデルでなければ、ROS2側の設定が間違っています（下記を参照）。
- CRCエラーや「message(s) lost」の行を探します。WiFiが不安定だと出ますが（B.5）、ROS2の設定のLiDARモデルが間違っていても出ます。

![期待どおりのLiDARモデルが表示されている。「message(s) lost」はWiFiのパケットが失われたことを示す。フォーラム #25より。](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### LD14P以外のLiDARを使う

モデルを**2か所**で変更します。

1. **ファームウェア。** `config.yaml`の`lidar:`セクションで、自分のモデル以外の`model:`の行をすべてコメントアウトし、スケッチデータを書き込み直します。起動時にSerial Monitorに`LIDAR model`と自分のモデルが表示されるはずです。
2. **ROS2。** コンテナ内で、`/ros_ws/src/makerspet_mini/config/telem.yaml`の`lidar_model`を設定します（たとえば`3IROBOTIX-DELTA-2G`）。変更を残すには、コンテナをコミットします（B.6）。

（[フォーラム #25](https://github.com/makerspet/support/discussions/25)。）配線ガイド（英語）：

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![BDC-30PのLiDARポートに配線したDelta-2G。フォーラム #25より。](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![LDS02RRのコネクターのピン配置。フォーラム #45より。](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Delta-2GのTXは3.3 Vではなく5 Vを出力します。TXに直列に抵抗（100 Ω〜10 kΩ）を入れることができます（[フォーラム #25](https://github.com/makerspet/support/discussions/25)）。

### LDS02RR用の安価な自作アダプター

公式のLDS02RRアダプターの送料が高すぎる場合は、[LDS02RR-ADPT-V030の回路図](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf)のとおりに配線したTB6612FNGでLiDARのモーターを駆動できます。コネクターの位置は製品写真（と、[フォーラム #45](https://github.com/makerspet/support/discussions/45)から引用した上のピン配置）でわかるので、ハウジングを開ける必要はありません。アダプターの製造用ファイル（CAM/CPL）は公開を終了しています。

### LiDARのUARTにはESP32のどのピンを使いますか？（ESP32-S3、WROVER）

- **ESP32-S3：** GPIO17（TX）とGPIO18（RX）のハードウェアシリアルポート1。
- **ESP32-WROVER：** GPIO16とGPIO17はPSRAM用に予約されています。LiDARのTX/RXをGPIO32/33に移してください。

LiDARが規定の回転数に達する前に止まる（モーターRPMエラー）場合は、`scan_rpm_err_thresh`を大きくして、回転が上がるまでの時間を与えます。

## B.8 地図作成とナビゲーション

### まず場所を整える

- LiDARが検出できない物は、（たとえば段ボールで）ふさいでください。黒い（反射しない）物や透明な物、レーザーの平面より低い物、目の粗い細かなメッシュのような非常に細い物、鏡や反射率の高い物、近赤外線を多く含む光（日光、白熱電球）が当たっている物です。
- ロボットは、厚いカーペットや高さ約5 mm（1/5″）を超える段差を越えられません。
- 地図作成中は周囲を動かさないでください。ドアの開け閉めもしないでください。
- 物を片付け、障害物の間に十分な空間を空けます。
- スロープはふさぎます。傾いた床はLiDARのレーザー平面を傾け、地図を乱します。

### 「Goal Failed」エラー

ロボットが安全な経路を見つけられません。たいていは障害物同士が近すぎるためです。障害物に触れなくても、近くを通りすぎる経路は選びません。

- きれいな地図になっていることを確認します。
- 障害物を取り除き、残りの障害物の間に十分な空間を空けます。

![きれいな地図。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

PCが遅いと、ナビゲーションが失敗することもあります。`Transform data too old when converting from odom to map`のようなエラーは、オドメトリーの処理に時間がかかりすぎたことを意味します。重いプログラムを閉じるか、速いPCを使ってください。

速度、インフレーション半径（ロボットが障害物からどれだけ離れるか）などの設定は、コンテナ内の`/ros_ws/src/makerspet_mini/config/navigation.yaml`にあります（[GitHub上のファイル](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)）。調整方法は「ROS2 Nav2 tuning」で検索してください。より良い値が見つかったら、ぜひフォーラムで共有してください。

!!! note
    ロボットの大きさを変えた場合（独自の構成）は、ファームウェアの`config.yaml`、URDF、場合によっては`navigation.yaml`も更新してください（[フォーラム #60](https://github.com/makerspet/support/discussions/60)）。

### 地図がゆがむ、または崩れる

直進も旋回もゆっくり行いながら地図を作ります。速く動くと、SLAMが地図を大きくゆがめます。まず`ros2 launch kaiaai_bringup monitor_robot.launch.py`でセンサーを確認し、それから遠隔操作で走らせて地図を作ります。最初は単純な部屋（中央に障害物が1つ）から始めてください。

ロボットが動いているときに限って地図がゆがむ場合は、エンコーダーのキャリブレーション（次の項目）も確認してください。

### 地図がゆがむ、またはロボットが地図の外へ走り出す（エンコーダーのキャリブレーション）

実際のホイールの速度が指令した速度と合っていない可能性があります。たいていは、`config.yaml`のエンコーダーのPPR（1回転あたりのパルス数）が間違っているのが原因です。

1. 現在の値を読み取ります。

        ros2 param get /pet motor.encoder.ppr

    `motor.left.encoder.now`、`motor.right.encoder.now`、`motor.left.rpm.now`、`motor.right.rpm.now`、`base.wheel.diameter`、`base.wheel.track`も役に立ちます。

2. ホイール1回転分のエンコーダーのカウントを数え、4で割ります。ファームウェアは直交エンコーダーのエッジに合わせて設定されたPPRを4倍するので、1倍の値を入力します。
3. 正しいPPRと、モーターが実際に出せるMax RPMを設定し、スケッチデータを書き込み直します。


### ロボットが直進すると、スキャンや地図が横にずれる

直進するとスキャンや地図がロボットと一緒にずれるが、旋回は正しく見える（そしてオドメトリーはキャリブレーション済みの）場合、LiDARがURDFのフレームに対して回転して取り付けられています。レーザーのジョイントの`rpy`に、それに合ったヨーのオフセットを加えてください。LiDARを180度回して取り付けた場合は、3.14 radを加えます。

### ナビゲーション中のロボットの動きが遅すぎる

ナビゲーションの速度を決めるのは、遠隔操作ではなくNav2のコントローラーです。`navigation.yaml`の`controller_server`セクションの`FollowPath`の下にあります。

- `max_vel_x`：前進の最高速度（m/s、既定は0.22）。いちばん重要な値です。少しずつ（たとえば0.30まで）上げ、`max_speed_xy`も同じ値にします。
- `max_vel_theta`：旋回の最高速度（rad/s、既定は1.0）。
- `acc_lim_x`と`acc_lim_theta`：目標速度に早く達するように、必要に応じて上げます。

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)には、駆動系の上限が`max_lin_vel: 0.4` m/sと`max_ang_vel: 7.72` rad/sと書かれています（200 RPMのモーターで、90%に抑えた値）。そのため`max_vel_x`は0.4より十分低くしてください。速度を上げるほどプランナーが反応できる時間が短くなるので、値は少しずつ上げてテストしてください。

編集したら、ナビゲーションのlaunchを再起動します。変更を残すには、実行しているイメージのタグでコンテナをコミットします。

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### ロボットからコツコツという音がする

部品を3Dプリントした場合は、キャスターホイールについてスライサーの**Seam Position**（シーム位置）を**Random**にしてください。そうしないと、シームのせいでコツコツと音がすることがあります。ホイールも同じようにしてください。そうしないと、ロボットが少しふらつくことがあります（付録D）。

## B.9 Serial Monitorの出力例

### 正常な起動：WiFiとROS2のPCに接続済み

リセット後に正常に動作しているロボットの出力です（ブートROMの行は省略）。

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

これは電池をオフにしてUSB給電で取ったものなので、電圧は約1 V、LiDAR RPMはゼロです。電池をオンにすれば、電池の電圧とゼロでないLiDAR RPMが表示されるはずです（B.7）。

どこで止まるかによって、確認する場所がわかります。

- `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`で止まる：WiFi設定モードです。`KAIA.AI`に接続して設定してください（B.5）。
- `Connecting to WiFi ...`を繰り返す：「ESP32がWiFiに接続しない」（B.5）を参照してください。
- `Connecting to Micro-ROS agent ...`を繰り返す：「ESP32がWiFiには接続するが、ROS2のPCに接続しない」（B.5）を参照してください。

### ファームウェアは書き込んだが、スケッチデータがない

キットのESP32-Eでは次のように表示されます。

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

スケッチデータを書き込みます（第3章）。
