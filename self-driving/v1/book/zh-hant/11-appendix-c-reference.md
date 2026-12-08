# 附錄 C. 快速參考

## 啟動機器人軟體

**Windows（PowerShell）。**先啟動 Docker Desktop 和 X 伺服器（XLaunch，顯示編號 0）。

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu（終端機）。**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**在執行中的容器裡再開一個 shell**（在 Ubuntu 上，前面加上 `sudo`）：

```
docker exec -it makerspet bash
```

**停止仍在執行的容器**（例如沒有執行 `exit` 就關掉了視窗）：

```
docker container stop makerspet
```

**保留你在容器內所做的變更：**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2 指令（在容器內）

| 工作 | 指令 |
|---|---|
| 連接實體機器人 | `ros2 launch kaiaai_bringup physical.launch.py` |
| 用鍵盤駕駛 | `ros2 run kaiaai_teleop teleop_keyboard` |
| 在 RViz 中查看光達掃描 | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| 邊駕駛邊建圖（SLAM + Nav2） | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| 自動探索 | `ros2 launch explore_lite explore.launch.py` |
| 儲存地圖 | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| 在已儲存的地圖上導航 | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| 啟動模擬（Gazebo） | `ros2 launch kaiaai_gazebo world.launch.py` |
| 在模擬中建圖 | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| 讀取機器人參數 | `ros2 param get /pet motor.encoder.ppr` |

更多指令請見 [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) 上的指令速查表；容器啟動時會顯示這個連結。

## 遙控按鍵

| 按鍵 | 動作 |
|---|---|
| `w` / `x` | 提高 / 降低前進速度（持續按 `x` 可以倒車） |
| `a` / `d` | 加快向左 / 向右轉 |
| `s` | 停止轉向，保持直行 |
| `Space` | 停止 |
| `Ctrl-C` | 結束 |

## ESP32 狀態 LED

| LED | 意義 |
|---|---|
| 恆亮 | WiFi 設定（AP）模式：連上 `KAIA.AI` 網路，用瀏覽器開啟 http://192.168.4.1 |
| 慢閃，每秒一次 | 正在連接 WiFi |
| 極慢閃，每 20 秒一次 | 已連上 WiFi，正在連接執行 ROS 2 的電腦 |
| 快閃 | 已連上執行 ROS 2 的電腦 |

**重設 WiFi 設定：**按一下 ESP32 的重置（EN）鍵後放開，然後在一秒內按住 BOOT 鍵，直到 LED 恆亮。放開 BOOT 鍵；ESP32 會重新啟動並進入 WiFi 設定模式。

## 本書使用的版本

| 項目 | 版本 |
|---|---|
| Arduino IDE | 1.8.19（建議）或 2.x |
| ESP32 開發板套件（esp32 by Espressif） | 2.0.17；避免使用 2.0.15 和 3.x |
| 機器人韌體 | Kaia.ai 0.8.x（`-iron`） |
| ROS 2 | Iron，Docker 映像檔 `kaiaai/kaiaai:iron`（Jazzy：`kaiaai/kaiaai:jazzy`） |
| 電腦作業系統 | Windows 10/11 搭配 WSL2，或 Ubuntu 22.04 |

## 連結

以下連結的內容皆為英文。

**教學與協助**

- 影片課程播放清單：[youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- 最新的組裝指南與常見問題：[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- 模擬教學：[makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- 支援論壇：[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord：[discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**軟體與設定**

- 機器人韌體：[github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2 套件與指令速查表：[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- 機器人模型、導航與遙控設定：[github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- 預設的 `config.yaml`（BDC-30P）：[github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- 設定檔參考說明：[blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- 原生安裝腳本（不使用 Docker）：[github.com/kaiaai/install](https://github.com/kaiaai/install)

**其他光達**

- [YDLIDAR X3、X3PRO、X2、X2L、X4 和 SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A、2B 和 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D 列印**

列印檔案和 Fusion 360 模型：[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) 的「Download Files for 3D Printing」區塊。請見附錄 D。
