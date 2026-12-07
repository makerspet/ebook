# 付録 C. クイックリファレンス

## ロボットのソフトウェアを起動する

**Windows（PowerShell）。** 先にDocker DesktopとXサーバー（XLaunch、ディスプレイ番号0）を起動します。

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu（ターミナル）。**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**実行中のコンテナで別のシェルを開く**（Ubuntuでは先頭に`sudo`を付けます）：

```
docker exec -it makerspet bash
```

**まだ動いているコンテナを停止する**（`exit`せずにウィンドウを閉じた後など）：

```
docker container stop makerspet
```

**コンテナ内で行った変更を保存する：**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2のコマンド（コンテナ内）

| 作業 | コマンド |
|---|---|
| 実機のロボットに接続する | `ros2 launch kaiaai_bringup physical.launch.py` |
| キーボードで操縦する | `ros2 run kaiaai_teleop teleop_keyboard` |
| RVizでLiDARのスキャンを見る | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| 走行しながら地図を作る（SLAM + Nav2） | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| 自動で探索する | `ros2 launch explore_lite explore.launch.py` |
| 地図を保存する | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| 保存した地図でナビゲートする | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| シミュレーション（Gazebo）を起動する | `ros2 launch kaiaai_gazebo world.launch.py` |
| シミュレーションで地図を作る | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| ロボットのパラメーターを読む | `ros2 param get /pet motor.encoder.ppr` |

ほかのコマンドは、[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)のコマンド早見表にあります。このリンクはコンテナの起動時にも表示されます。

## 遠隔操作のキー

| キー | 動作 |
|---|---|
| `w` / `x` | 前進速度を上げる / 下げる（`x`を押し続けると後退） |
| `a` / `d` | 左 / 右への旋回を速くする |
| `s` | 旋回をやめて直進する |
| `Space` | 停止 |
| `Ctrl-C` | 終了 |

## ESP32の動作LED

| LED | 意味 |
|---|---|
| 点灯したまま | WiFi設定（AP）モード：`KAIA.AI`ネットワークに接続し、ブラウザーでhttp://192.168.4.1を開く |
| ゆっくり点滅（1秒に1回） | WiFiに接続中 |
| とてもゆっくり点滅（20秒に1回） | WiFiに接続済み、ROS 2のPCに接続中 |
| 速く点滅 | ROS 2のPCに接続済み |

**WiFi設定のリセット：** ESP32のリセット（EN）ボタンを押して離し、1秒以内にBOOTを押して、LEDが点灯したままになるまで押し続けます。BOOTを離すと、ESP32はWiFi設定モードで再起動します。

## この本で使ったバージョン

| 項目 | バージョン |
|---|---|
| Arduino IDE | 1.8.19（推奨）または2.x |
| ESP32ボードパッケージ（esp32 by Espressif） | 2.0.17。2.0.15と3.xは避ける |
| ロボットのファームウェア | Kaia.ai 0.8.x（`-iron`） |
| ROS 2 | Iron、Dockerイメージ`kaiaai/kaiaai:iron`（Jazzy：`kaiaai/kaiaai:jazzy`） |
| PCのOS | Windows 10/11とWSL2、またはUbuntu 22.04 |

## リンク

**説明とサポート**（リンク先はすべて英語です）

- 動画講座の再生リスト：[youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- 最新の組み立てガイドとFAQ：[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- シミュレーションのチュートリアル：[makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- サポートフォーラム：[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord：[discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**ソフトウェアと設定**

- ロボットのファームウェア：[github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2パッケージとコマンド早見表：[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- ロボットのモデル、ナビゲーションと遠隔操作の設定：[github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- デフォルトの`config.yaml`（BDC-30P）：[github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- 設定ファイルのリファレンス：[blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- ネイティブインストール用スクリプト（Dockerなし）：[github.com/kaiaai/install](https://github.com/kaiaai/install)

**ほかのLiDAR**

- [YDLIDAR X3、X3PRO、X2、X2L、X4、SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A、2B、2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3Dプリント**

印刷用ファイルとFusion 360のモデル：[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)の「Download Files for 3D Printing」セクション。付録Dを参照してください。
