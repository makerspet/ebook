# 3. 上传固件，完成机器人上电调试

视频（英文）：[Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

你将把固件及其配置（“sketch 数据”）上传到 ESP32，把机器人连上你的 WiFi，并在电脑上启动 ROS2 软件。最后，你将用键盘驱动车轮，并看到实时的激光雷达数据。

你需要组装好的机器人（第 1 章）和第 2 章装好的电脑软件。大约需要 30 分钟。

## 上传固件

以下步骤使用 Arduino IDE 2.x。如果用 IDE 1.8.19，请看下面的[如果你使用 Arduino IDE 1.8.19](#ide1-upload)；只有菜单不同。

1. 打开 `kaiaai-esp32` sketch。如果 IDE 提示更新库或开发板，点击 **LATER**。

   ![关闭更新弹窗。不要更新。](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. 在电路板电源开关**关闭**的状态下，用 USB 把 ESP32 连到电脑。

   ![把 USB 线插到 ESP32 上。](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. 在开发板选择框中选择 **DOIT ESP32 DEVKIT V1** 和你的 COM 口（视频中是 `COM3`）。

   ![选择开发板和 COM 口。](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. 点击 **Upload**（右箭头）。第一次编译需要一些时间。
5. 当输出显示 `Connecting....` 时，按住 **BOOT** 3 到 5 秒，让 ESP32 进入下载模式。

   <div class="pair" markdown="1">
   ![上传开始连接…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…现在按住 BOOT 3–5 秒。](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "视频录制后的更新"
    有些 ESP32 开发板不需要按 BOOT；如果不按也能上传成功，那就没问题。如果失败并提示 `Failed to connect to ESP32: No serial data received`，重试，并在 `Connecting...` 一出现就按下 BOOT。

6. 确认上传成功：输出以 `Hash of data verified.` 和 `Hard resetting via RTS pin...` 结尾。

   ![固件上传成功。](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. 以 **115200 baud** 打开 **Tools → Serial Monitor**（串口监视器），然后按 ESP32 的 **EN**（复位）键。

   ![按 ESP32 的复位（EN）键。](frames/press_esp32_reset.jpg)

8. ESP32 启动并请求 sketch 数据，这是正常的：

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 请求 sketch 数据。](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## 上传 sketch 数据

sketch 数据就是机器人的配置文件 `config.yaml`，外加 WiFi 设置网页。它存放在单独的闪存区域（SPIFFS）中，所以要单独上传。

1. **关闭 Serial Monitor**；它会占用 COM 口，导致上传失败。
2. 打开 **Sketch → Show Sketch Folder**，进入 `data` 文件夹。里面有固件上电时加载的 `config.yaml`、其他硬件的配置文件、`favicon.png` 和 `index.html`。

   ![data 文件夹。](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. 删除**除** `config_mini_bdc_30p.yaml` **以外**的所有 `.yaml` 文件，它是 BLD-120MM-PACK 配 BDC-30P 驱动板的配置。保留 `favicon.png` 和 `index.html`。
4. 把 `config_mini_bdc_30p.yaml` 改名为 `config.yaml`。它设定 ESP32 的引脚、电机和激光雷达型号。

   <div class="pair" markdown="1">
   ![只保留 BDC-30P 的配置…](yt:tKfVU1n5TjA@1:44)
   ![…并把它改名为 config.yaml。](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. 在代码窗口里点一下，按 **Ctrl+Shift+P**，输入 `Upload`，点击 **Upload SPIFFS to Pico/ESP8266/ESP32**。出现 `Connecting....` 时，按住 **BOOT** 3 到 5 秒。

   ![选择 Upload SPIFFS to Pico/ESP8266/ESP32。](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   确认上传成功：IDE 显示 **SPIFFS upload completed!**

   ![sketch 数据上传完成。](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. 如果一开始就失败并提示 `ERROR: No port specified, check IDE menus.`，重启 IDE 后重试。这种情况很常见。

   ![一个常见的 SPIFFS 上传错误。](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "如果 sketch 数据仍然上传失败"
    - `Could not open COM3, the port doesn't exist`：关闭 Serial Monitor，检查 USB 线，重试。
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`：`data` 中有文件名超过 30 个字符。
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`：IDE 中选错了开发板。

    更多内容见附录 B。

7. 关闭 SPIFFS Upload 输出标签页，重新打开 Serial Monitor，按 **EN**。ESP32 加载 `config.yaml`，进入 WiFi 配置模式：

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![配置已加载；可以进行 WiFi 配置了。](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## 如果你使用 Arduino IDE 1.8.19 {: #ide1-upload }

如果你用的是 IDE 2.x，跳过本节。如果用 IDE 1.8.19，请按以下步骤操作，代替上面两节。

### 上传固件

1. 打开 `kaiaai-esp32` sketch。如果 IDE 提示更新库或开发板，拒绝更新。
2. 在电路板电源开关**关闭**的状态下，用 USB 把 ESP32 连到电脑。

   ![把 USB 线插到 ESP32 上。](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. 选择 **Tools → Board → ESP32 Arduino → ESP32 Dev Module**。

   ![选择 ESP32 Dev Module。](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. 在 **Tools → Port** 中选择你的 COM 口。
5. 点击 **Upload**（右箭头）。第一次编译需要一些时间。
6. 当输出显示 `Connecting....` 时，按住 **BOOT** 3 到 5 秒。

   ![现在按住 BOOT 3–5 秒。](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "视频录制后的更新"
    有些 ESP32 开发板不需要按 BOOT；如果不按也能上传成功，那就没问题。如果失败并提示 `Failed to connect to ESP32: No serial data received`，重试，并在 `Connecting...` 一出现就按下 BOOT。

7. 等待上传结束，确认上传成功：输出以 `Hash of data verified.` 和 `Hard resetting via RTS pin...` 结尾。

   ![在 IDE 1.8.19 中上传固件。](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. 打开 **Tools → Serial Monitor**，把波特率设为 **115200**。
9. 按 ESP32 的 **EN**（复位）键。

   ![按 ESP32 的复位（EN）键。](frames/press_esp32_reset.jpg)

10. 确认 ESP32 启动了新固件，并请求 sketch 数据：

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 启动了新固件。](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### 上传 sketch 数据

1. **关闭 Serial Monitor。**它打开时会占用 COM 口，sketch 数据会上传失败。
2. 打开 **Sketch → Show Sketch Folder**，进入 `data` 文件夹。
3. 删除**除** `config_mini_bdc_30p.yaml` **以外**的所有 `.yaml` 文件。保留 `favicon.png` 和 `index.html`。
4. 把 `config_mini_bdc_30p.yaml` 改名为 `config.yaml`。

   ![把它改名为 config.yaml。](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. 运行 **Tools → ESP32 Sketch Data Upload**。

   ![Tools → ESP32 Sketch Data Upload。](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. 当输出显示 `Connecting....` 时，按住 **BOOT** 3 到 5 秒。

   <div class="pair" markdown="1">
   ![输出显示 Connecting…](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…现在按住 BOOT 3–5 秒。](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. 确认上传成功：状态栏显示 **SPIFFS Image Uploaded**，输出以 `Hash of data verified.` 和 `Hard resetting via RTS pin...` 结尾。

   ![sketch 数据上传成功。](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "如果 sketch 数据上传失败"
    - `Could not open COM3, the port doesn't exist`：关闭 Serial Monitor，检查 USB 线，重试。
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`：`data` 中有文件名超过 30 个字符。
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`：IDE 中选错了开发板。

    更多内容见附录 B。

8. 重新打开 **Tools → Serial Monitor**。
9. 按 ESP32 的 **EN**（复位）键。
10. 确认 ESP32 加载了 `config.yaml`，并进入 WiFi 配置模式：

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 启动并加载 config.yaml。](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## 配置机器人的 WiFi

在配置（AP）模式下，ESP32 会创建自己的热点 `KAIA.AI`。连上这个热点，通过一个网页把你的 WiFi 名称和密码，以及运行 ROS2 软件的电脑的 IP 地址告诉机器人。

1. 在 AP 模式下，ESP32 的蓝色活动指示灯**常亮**。

   ![活动指示灯常亮：AP 模式。](yt:tKfVU1n5TjA@4:04)

   | 活动指示灯 | 机器人在做什么 |
   |---|---|
   | 常亮 | AP 模式，等待 WiFi 配置 |
   | 慢闪，每秒一次 | 正在连接你的 WiFi |
   | 很慢地闪，每 20 秒一次 | 已连上 WiFi，正在连接运行 ROS2 的电脑 |
   | 快闪 | 已连上运行 ROS2 的电脑 |

2. 在电脑上的 PowerShell 或 `cmd.exe` 中运行：

    ```
    ipconfig
    ```

3. 记下 **Wireless LAN adapter Wi-Fi**（无线局域网适配器 Wi-Fi）下的 **IPv4 Address**（视频中是 `192.168.1.113`），不要用 VMware 或其他虚拟网卡的地址。

   ![记下 Wi-Fi 适配器的 IPv4 Address。](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. 把电脑连到开放的 **KAIA.AI** 网络。

   ![连接 KAIA.AI。](yt:tKfVU1n5TjA@4:34)

5. 在浏览器中打开 `http://192.168.4.1`，进入 **Kaia.ai Robot Configurator**。

   ![Kaia.ai Robot Configurator。](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. 在 **SSID 2.4GHz** 中输入你的 WiFi 名称，在 **WiFi Password** 中输入密码。
7. 在 **Local PC IPv4** 中输入第 3 步记下的电脑 IPv4 地址，点击 **Connect**。

   ![填好 WiFi 和电脑 IP，然后点击 Connect。](yt:tKfVU1n5TjA@5:06)

!!! warning "只支持 2.4 GHz WiFi"
    ESP32 不能使用 5 GHz。如果你的路由器为两个频段设置了不同的网络名称，填 2.4 GHz 的那个（视频中是 `NETGEAR48`，不是 `NETGEAR48_5G`）。

8. 页面显示 **Connecting to WiFi...** 和保存的设置（`dest_port 8888` 是机器人连接电脑所用的端口）。机器人把设置保存到 `/network.yaml`，重启后连上你的 WiFi：

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![机器人重启并连上了你的 WiFi。](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. 继续之前，确认你的电脑已经重新连上你的 WiFi。

!!! note "如果电脑的 IP 地址变了"
    比如路由器重启之后，机器人能连上 WiFi，却找不到电脑。重置机器人的 WiFi 设置（见本章末尾），然后输入新地址。

## 在电脑上启动机器人软件

1. 确认 Docker Desktop 正在运行。

   ![Docker Desktop 必须在运行。](yt:tKfVU1n5TjA@5:30)

2. 确认 X 服务器正在运行；它负责在桌面上显示机器人软件的窗口（RViz）。视频中用的是 VcXsrv，通过 XLaunch 启动：把 **Display number** 设为 `0`，然后一路点击 **Next** 直到 **Finish**。

   ![在 XLaunch 中把 Display number 设为 0。](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. 打开 Windows PowerShell，启动机器人软件容器：

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![启动 kaiaai/kaiaai:iron 容器。](yt:tKfVU1n5TjA@5:54)

   提示符会变成类似 `root@6028bbee19de:/ros_ws#` 的样子：这是容器里的 Linux shell。机器人通过 8888/udp 端口与电脑通信，所以是 `dest_port 8888`。

!!! tip "如果 docker run 失败"
    - `error during connect: ... dockerDesktopLinuxEngine ...`：启动 Docker Desktop。
    - `Conflict. The container name "/makerspet" is already in use`：上次的容器还在运行。运行 `docker container stop makerspet` 后重试。下次请用 `exit` 退出每个 shell，而不是直接关窗口。
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`：重启电脑。

## 机器人上电调试，测试电机

1. 打开 Arduino 的 Serial Monitor，查看机器人的消息。
2. 把机器人架在一个底座上（例如一个小盒子），让车轮可以空转。

   ![车轮悬空。](yt:tKfVU1n5TjA@6:10)

3. 把电源开关拨到**开**，按 **EN**。机器人会连上你的 WiFi，并尝试连接你的电脑（`Connecting to Micro-ROS agent 192.168.1.113 ...`）。如果 WiFi 连接失败，再按一次 **EN**。
4. 在容器 shell 中运行：

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![运行实体机器人的 launch 文件。](yt:tKfVU1n5TjA@6:26)

5. 机器人连接成功，Serial Monitor 定期打印状态：

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![机器人在 Serial Monitor 中报告状态。](frames/telem_robot_status.jpg)

6. 活动指示灯现在快速闪烁。

!!! tip "看懂状态行"
    `Telem` 显示激光雷达转速、车轮转速、电池电压和 WiFi 信号强度（RSSI）。**LiDAR RPM 不能为零。**如果一直是 `0.00`，检查激光雷达的接线，以及 `config.yaml` 是否与你的激光雷达匹配（默认是 LD14P）。

!!! update "视频录制后的更新：杀毒软件"
    杀毒软件可能会阻止机器人连接你的电脑。我的 Avast 从 2025 年 12 月开始拦截这些端口。如果机器人连上了 WiFi，却始终连不上电脑，试试关闭杀毒软件。

!!! tip "连上了 WiFi，却连不上电脑？"
    如果 `Connecting to Micro-ROS agent ...` 反复出现，却没有 `success`：

    - 检查容器中的 `physical.launch.py` 是否在运行。
    - 检查机器人和电脑在同一个网络中，并且该网络没有阻止设备之间互相通信（“客户端隔离”），咖啡馆、餐厅和大学的网络常常这样做。
    - 检查电脑的 IP 地址没有变化。
    - 确认电脑接受来自局域网的连接，并且杀毒软件没有拦截（见上面的方框）。

    更多内容见附录 B。

7. 在 Windows Terminal 中按 **Alt+Shift+-**，把窗口水平拆分出第二个 PowerShell 窗格。
8. 在新窗格里点一下，在正在运行的容器中再打开一个 shell：

    ```
    docker exec -it makerspet bash
    ```

9. 运行键盘遥控程序：

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![容器里的第二个 shell 运行 teleop_keyboard。](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "进阶：命令历史"
    在容器 shell 中，按**上**、**下**方向键可以翻出常用的机器人命令。这些命令在构建 Docker 镜像时就预先写进了 bash 历史记录。

10. 选中遥控窗格，驱动车轮：
    - 反复按 **w**，向前加速到最大速度。在 Serial Monitor 中观察车轮转速上升。
    - 按几次 **x**，减速并倒转。
    - 按**空格**停止，然后按 **d** 向右原地转。
    - 按**空格**停止，然后按 **a** 向左原地转。
    - 按**空格**停止。

    ![车轮以最大速度转动。](yt:tKfVU1n5TjA@7:12)

如果两个车轮都朝正确方向转，电机就没问题。如果某个车轮不转、反转或只能全速转，请看附录 B。

## 检查激光雷达

1. 关闭电源，拔下 USB 线。
2. 用 **M3 内六角圆头螺丝**把激光雷达重新装到雷达支柱上。

   ![重新装上激光雷达。](yt:tKfVU1n5TjA@7:48)

3. 在一个 PowerShell 窗格里点一下，按 **Alt+Shift+-** 拆分它。如果新窗格开错了位置，在里面输入 `exit` 后重试。
4. 再打开一个容器 shell，启动激光雷达可视化：

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![第三个 shell 打开 RViz。](yt:tKfVU1n5TjA@8:14)

   一个空的 RViz 窗口会打开。

5. 打开机器人电源。RViz 中的白点就是激光雷达看到的东西；红色箭头表示机器人的朝向。

   ![RViz 中的实时激光雷达扫描。](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz 打不开？"
    `could not connect to display host.docker.internal:0.0` 说明 X 服务器没有运行。启动它（display number 设为 0），然后重新运行命令。

!!! note
    通过 WiFi 偶尔出现 `message(s) lost` 和 `RESULT_CRC_ERROR` 是正常的。要让它们少出现，请给机器人强一些的 WiFi 信号，并在机器人运行时让网络保持空闲：例如，不要在同一个 WiFi 上的另一台电脑或手机上看视频。

## 关机

1. 关闭机器人电源。
2. 在每个 shell 中按 **Ctrl+C**。
3. 在每个 shell 中输入 `exit`。退出 `docker run` 的 shell 会停止容器，而 `--rm` 会删除它，下次就能再用这个名字。

接下来，你将给你家建图，并让机器人自主导航、绕开障碍物。

## 重置机器人的 WiFi 设置

要更换 WiFi 网络或电脑的 IP 地址：

1. 给 ESP32 通电（USB 或电池）。
2. 按 **EN**，然后在 1 秒内按住 **BOOT**。LED 快速闪烁。
3. 一直按住，直到 LED 变为常亮。
4. 松开 **BOOT**。ESP32 重启进入 AP 模式；按上面的方法重新配置 WiFi。

<div class="pair" markdown="1">
![按 EN，然后按住 BOOT。](yt:tKfVU1n5TjA@9:16)
![松开 BOOT：进入 WiFi 配置模式。](yt:tKfVU1n5TjA@9:24)
</div>

完整文档和故障排除：[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) 和附录 B。
