# 附录 C. 速查手册

## 启动机器人软件

**Windows（PowerShell）。**先启动 Docker Desktop 和 X 服务器（XLaunch，显示编号 0）。

```
docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
```

**Ubuntu（终端）。**

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

**在运行中的容器里再打开一个 shell**（在 Ubuntu 上，前面加 `sudo`）：

```
docker exec -it makerspet bash
```

**停止仍在运行的容器**（例如没有执行 `exit` 就关掉了窗口）：

```
docker container stop makerspet
```

**保留你在容器内所做的修改：**

```
docker container commit makerspet kaiaai/kaiaai:iron
```

## ROS 2 命令（在容器内）

| 任务 | 命令 |
|---|---|
| 连接实体机器人 | `ros2 launch kaiaai_bringup physical.launch.py` |
| 用键盘驾驶 | `ros2 run kaiaai_teleop teleop_keyboard` |
| 在 RViz 中查看激光雷达扫描 | `ros2 launch kaiaai_bringup monitor_robot.launch.py` |
| 边驾驶边建图（SLAM + Nav2） | `ros2 launch kaiaai_bringup navigation.launch.py slam:=True` |
| 自动探索 | `ros2 launch explore_lite explore.launch.py` |
| 保存地图 | `ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0` |
| 在已保存的地图上导航 | `ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml` |
| 启动仿真（Gazebo） | `ros2 launch kaiaai_gazebo world.launch.py` |
| 在仿真中建图 | `ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True` |
| 读取机器人参数 | `ros2 param get /pet motor.encoder.ppr` |

更多命令见 [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) 上的命令速查表；容器启动时会显示这个链接。

## 遥控按键

| 按键 | 作用 |
|---|---|
| `w` / `x` | 提高 / 降低前进速度（一直按 `x` 可以倒车） |
| `a` / `d` | 加快向左 / 向右转 |
| `s` | 停止转向，保持直行 |
| `Space` | 停止 |
| `Ctrl-C` | 退出 |

## ESP32 状态 LED

| LED | 含义 |
|---|---|
| 常亮 | WiFi 配置（AP）模式：连接 `KAIA.AI` 网络，在浏览器中打开 http://192.168.4.1 |
| 慢闪，每秒一次 | 正在连接 WiFi |
| 极慢闪，每 20 秒一次 | 已连上 WiFi，正在连接运行 ROS 2 的电脑 |
| 快闪 | 已连上运行 ROS 2 的电脑 |

**重置 WiFi 设置：**按下并松开 ESP32 的复位（EN）键，然后在一秒内按住 BOOT 键，直到 LED 常亮。松开 BOOT 键；ESP32 会重启并进入 WiFi 配置模式。

## 本书使用的版本

| 项目 | 版本 |
|---|---|
| Arduino IDE | 1.8.19（推荐）或 2.x |
| ESP32 开发板支持包（esp32 by Espressif） | 2.0.17；避免使用 2.0.15 和 3.x |
| 机器人固件 | Kaia.ai 0.8.x（`-iron`） |
| ROS 2 | Iron，Docker 镜像 `kaiaai/kaiaai:iron`（Jazzy：`kaiaai/kaiaai:jazzy`） |
| 电脑操作系统 | Windows 10/11 + WSL2，或 Ubuntu 22.04 |

## 链接

以下链接的内容均为英文。

**教程和帮助**

- 视频课程播放列表：[youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV](https://www.youtube.com/playlist?list=PLOSXKDW70aR8uA1IFahSKVuk5ODDfjTZV)
- 最新组装指南和常见问题：[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
- 仿真教程：[makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
- 支持论坛：[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
- Discord：[discord.gg/3y2JKz5T25](https://discord.gg/3y2JKz5T25)

**软件和配置**

- 机器人固件：[github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)
- ROS 2 功能包和命令速查表：[github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai)
- 机器人模型、导航和遥控设置：[github.com/makerspet/makerspet_mini](https://github.com/makerspet/makerspet_mini/tree/iron/config)
- 默认 `config.yaml`（BDC-30P）：[github.com/kaiaai/firmware/.../data/config.yaml](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
- 配置文件参考：[blog.kaia.ai/kaiaai-configuration-file](https://blog.kaia.ai/kaiaai-configuration-file)
- 原生安装脚本（不用 Docker）：[github.com/kaiaai/install](https://github.com/kaiaai/install)

**其他激光雷达**

- [YDLIDAR X3、X3PRO、X2、X2L、X4 和 SCL](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [Delta-2A、2B 和 2G](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [Xiaomi LDS02RR](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

**3D 打印**

打印文件和 Fusion 360 模型：见 [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) 的“Download Files for 3D Printing”部分。另见附录 D。
