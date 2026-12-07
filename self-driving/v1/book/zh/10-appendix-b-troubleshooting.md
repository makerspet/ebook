# 附录 B. 故障排除与常见问题

按症状列出最常见的问题。最新版本见 [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)（英文）。

在两个地方找线索：

- **ESP32。**用 USB 连接它，以 115200 波特率打开 Arduino 的 Serial Monitor（串口监视器），按 EN（复位）键。固件会打印它的配置、连接进度和遥测数据（见 B.9）。
- **ROS2。**阅读你启动它的那个 shell 中的输出。

## B.1 在哪里获得帮助

如果本附录没有涉及你的问题，可以提问（均为英文）：

- 在支持论坛：[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)。
- 在 [Maker's Pet Discord 服务器](https://discord.gg/3y2JKz5T25)上。

请附上你的 Serial Monitor 输出、完整的 ROS2 输出、确切的 `docker run` 命令、系统（带 WSL 的 Windows、Ubuntu、虚拟机）以及接线照片。导航问题请再附上 RViz 和终端的录屏，以及用手机拍的机器人视频。

## B.2 电源和电池

### 电池已接上，但没有电

- 检查板子的 ON/OFF 开关。
- 检查电池线接在正确的螺丝接线端子上，并且接触良好。测量板子电源端子上的电压。
- 检查极性。**极性接反会烧毁板子。**
- 在电池盒里晃动一下电池。测量每节电池的电压，以及电池盒端子上的电压。
- 检查开关打到 ON 时 ESP32 的电源 LED 是否亮起。

### 能用 18650 锂离子电池代替 6 节 5 号电池吗？

BDC-30P 板是为碱性电池设计的，对充电电池**没有板载保护**。如果你仍然要用，120 mm 底板可以装下一个双节 18650 电池盒：

- 使用串联的**带保护板**的电池（短路、过流、过充、过放等保护）。
- 把电池取出来，用你自己的充电器充电。
- 机器人持续电流最高约 3 A，峰值约 5 A；一般功耗要低得多（见[功耗](#power-consumption)）。

把后支柱装在底板外侧的备用孔上，用两颗 M3 沉头螺丝在电池后面装上电池盒挡块，并使用与后支柱位置匹配的较宽的雷达围圈。

!!! warning
    使用充电电池的风险由你自己承担。

!!! tip
    如果 18650 电池盒碰到雷达支柱，请对照第 1 章中 18650 改装的照片检查组装：后支柱应装在底板外侧的备用孔上。

### 电机用多高的电池电压驱动？（Vbat、Vmot、JP2）

板子把电池电压（Vbat）**升压**到电机电压（Vmot），并需要约 2 V 的余量：

- Vmot 为 12 V 时（JP2 短接，默认），Vbat 须约为 6–10 V。3S 锂聚合物电池（11.1 V）无法可靠工作；请用 2S 电池组（约 7.4 V）。
- Vmot 为 24 V 时（JP2 断开），Vbat 可约为 6–21 V。

JP2 选择的是 Vmot 输出；它不会把电池原始电压直接送给电机。

### 功耗 {: #power-consumption }

测量条件：9 V 电池，ESP32 通过 WiFi 连接运行 ROS2 的电脑（USB 已拔下），LDROBOT LD14P 激光雷达运转，两个 12 V N20 电机，固件 0.8.0-iron：

| 状态 | 电池电流 |
|---|---|
| 两个电机都关闭 | 约 240 mA |
| 两个电机全速空转 | 约 430–450 mA |

## B.3 电机和编码器

### 电机不转，或者表现异常

先检查机械和接线：

- 确保板子支柱的卡舌没有碰到电机（见图）。被卡住的电机可能会烧毁。
- 检查开关处于 ON，电池已接好且电量充足。
- **仔细检查电机连接**，这是最常见的问题：
    - 电机的接插件外壳可能会向上滑出插针。把它完全按回去。
    - 确保电机线接在正确的螺丝接线端子上。
    - 螺丝接线端子里的线可能断掉或接触不良。按第 1 章的方法做出可靠的连接。
- 检查每个电机上的绿色 LED。不亮说明编码器没有供电：检查电池、开关以及线缆两端的连接。
- 不要让碎屑进入齿轮箱；它会卡死齿轮并烧毁电机。
- 不要把电机螺丝拧得过紧。变形的塑料件（包括底板）可能会卡住齿轮或编码器盘，烧毁电机。
- 轻轻转动磁铁来带动电机的芯轴。它应该能自由转动；如果转不动，电机或其齿轮箱可能卡住了。
- 弯曲的编码器传感器可能会碰到编码器轮。把它们掰回原位，并检查磁铁能自由转动。

![支柱卡舌不能像这里这样碰到电机。](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

然后测试：在 ROS2 中启动键盘遥控，按 **W** 让电机正转。

### 电机完全不动

- 检查是否有线缆挡住了编码器磁铁。
- 检查两个电机都没有机械卡死。
- 检查 M1 和 M2 线牢固地接在板子上。
- 检查电池电量充足。

### 一个电机正常，另一个不转

交换两个电机（见第 1 章）。如果问题跟着电机走，就是电机或它的线缆有问题；如果问题留在同一侧，检查那一侧板子上的连接。

### 无论发什么指令，电机都朝一个方向全速转

前进、后退和停止的结果都一样。

- 交换该电机的 ENCA 和 ENCB 编码器线。
- 检查两根编码器线都连接可靠。

### 电机只会全速转，但能改变方向

很可能某根编码器线接触不良，在板子端或电机端。

### 两个电机都以一个固定速度转动，反复按键也不改变

通常是电机接线问题。试着交换 M+ 和 M−，和/或 ENCA 和 ENCB（[论坛 #63](https://github.com/makerspet/support/discussions/63)）。

### 电机转向反了，但其他方面响应正常

先交换该电机的 ENCA 和 ENCB 线，再交换它的 M1 和 M2 线。

### 电机转动不均匀

- 检查是否有不稳定的接线。
- 如果用的是第三方电机（不是 Maker's Pet 的），可能需要调整 `config.yaml` 中的电机 PID 系数。

### 电机速度突然变化

检查电机编码器板上的焊点，补焊所有松动的元件。

![N20 编码器板上一个焊接不良的霍尔传感器。](yt:jNF1pKFe9b8@0:02)

### 上电时、WiFi 连上之前电机就全速转

ESP32 的一些电机驱动 GPIO 在启动或复位时会悬空或变为 HIGH，让电机全速转动，直到固件接管控制。这不是接线故障。在 `setup()` 的最开头用 `digitalWrite(pin, LOW);` 把这些引脚拉低。

### 我的电机不转、不变速或停不下来（外接电机驱动）

使用独立的电机驱动板时，固件对驱动器的 IN1/IN2 输入输出 PWM。TB6612FNG、DRV8871、DRV8833、DRV8835 和 L298N 都能用。有两点必须做到：

1. **把驱动器的使能引脚保持为 HIGH**，否则电机不会动。TB6612FNG 要把 PWMA、PWMB 和 STBY 拉高；L298N 要把 ENA 和 ENB 拉高（用板载跳线帽或接到 5 V）。可以直接接线拉高，也可以在 `setup()` 开头加上 `digitalWrite(PWMA, HIGH);`（其余同理）。
2. **在 `config.yaml` 中设置驱动器类型**（这些驱动器用 `IN1_IN2`），并映射每个电机的 GPIO。如果某个车轮转向反了或停不下来，交换该电机的 `in1`/`in2`，或其编码器的 `a`/`b`。

参见 [TB6612FNG 示例](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/)、下面的原理图（[论坛 #24](https://github.com/makerspet/support/discussions/24)）和[配置文件参考](https://blog.kaia.ai/kaiaai-configuration-file)（均为英文）。在 ESP32 的限制范围内任选 GPIO（[ESP32](https://makerspet.com/blog/esp32-gpio-limitations/)、[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)）。按这种方式接线的 L298N 无需修改固件和 `config.yaml` 就能工作（[论坛 #77](https://github.com/makerspet/support/discussions/77)）。

![TB6612FNG 与 30 针 ESP32 的接线；GPIO 编号仅为示例。来自论坛 #24。](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### 使用内置控制器的 BLDC 电机（ESC 型，FG 输出）

五线“ESC 型”BLDC 电机内置驱动器，因此不需要外接 ESC。在 `config.yaml` 中设置 `motor.driver.type: PWM_CW` 和 `motor.encoder.type: FG`，然后映射每一侧的 FG、PWM 和 CW GPIO。

- FG 只报告速度，不报告方向；方向由 CW/CCW 输入决定。
- PID 需要大约 1000 PPR。PPR 低的 FG 信号会让低速控制抖动。

!!! warning
    BLDC 电机的 PWM 和 CW 输入可能在内部被上拉到 12 V 或 24 V，这会损坏 ESP32。请使用电平转换器。

### 能用 IMU（BNO055、MPU6050）代替车轮编码器吗？

不能。没有内置的 IMU 支持，而且电机 PID 需要编码器来控制转速。你可以不用里程计来建图和导航（`navigation.yaml` 中的一个选项），但不能没有编码器。IMU 数据流是可以实现的，但并不简单：WiFi/UDP 链路会丢掉部分高频 IMU 数据包。

## B.4 Arduino IDE：编译和上传

### 编译失败：“This code runs on ESP32”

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

在 **Tools → Board → ESP32 Arduino** 下选择你的板子（通常是 ESP32 Dev Module）。如果没有列出 ESP32 Arduino，请添加 Espressif ESP32 开发板支持包（第 2 章和第 8 章）。

### 应该用哪个版本的 ESP32 开发板支持包？

用 **2.0.17**。

- 不要用 2.0.15：它的 HardwareSerial 有问题，激光雷达没有数据。请用 2.0.16 或更新版本。
- 不要用 3.x：它删除了 `ledcAttachPin` 和 `ledcSetup`，固件无法编译。

### “use of deleted function MotorController()”或“ledcAttachPin was not declared”

Arduino IDE 2.x 的 Library Manager（库管理器）可能会悄悄用同名库替换固件自带的 MotorController 和 PID 库。把固件的库重新复制到你的 Arduino 库文件夹，并重命名（例如 `MotorController_kaia`）。

sketch 中的 `#include` 行不需要修改：Arduino 是按头文件而不是文件夹名查找库的。另一种办法是从头重装 Arduino IDE，并且不安装任何第三方库，只用固件自带的库。

### 上传失败：“Failed to connect to ESP32: No serial data received”

上传停在 `Connecting......`：

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

重试，一出现 `Connecting...` 就按住 ESP32 的 **BOOT** 键 3–5 秒，然后松开。上传 sketch 数据（SPIFFS）时也一样。有些板子完全不需要按 BOOT。

### 在 Ubuntu 上上传失败：“No module named 'serial'”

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

安装 pyserial（第 8 章）：

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE 检测不到 ESP32 的 COM 口

- 确保 ESP32 已通电，电源 LED 亮着。
- 换一根 USB 线试试。有些线**只能充电**，没有数据线。
- ESP32 的 USB 转串口芯片可能坏了。把这块 ESP32 接到另一台电脑上试试，也在你的电脑上试试另一块 ESP32。

### SPIFFS 上传失败：“No port specified”或“Could not open COM3”

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

重启 Arduino IDE 后重试。

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **关闭 Serial Monitor**，这是最常见的原因；它会占用端口。
- 确保 ESP32 已连接，并且它的 USB 串口工作正常。
- 换一台电脑或另一块 ESP32 试试。

### SPIFFS 上传失败：“SPIFFS_write error(-10010)”

```
SPIFFS_write error(-10010): unknown
error adding file!
```

sketch 的 `data` 文件夹中有文件名太长。文件名请保持在 30 个字符以内。

### SPIFFS 上传失败：“This chip is ESP32-S3 not ESP32”

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

在 Arduino IDE 中选择正确的板子。

### Arduino IDE 2.x 中没有 SPIFFS 上传命令

Arduino IDE 2.x 需要单独的 SPIFFS 上传插件（第 2 章）：把插件 `.arduinoIDE` 文件夹里的所有内容复制到 `C:\Users\<your user name>\.arduinoIDE\plugins\`，然后重启 IDE。如果命令仍然不出现，就在 2.x 之外再装一个 Arduino IDE 1.8.19 及其 SPIFFS 插件（[论坛 #87](https://github.com/makerspet/support/discussions/87)）。

### 在 Ubuntu 上 SPIFFS 上传无故失败

插件生成了镜像，似乎没有尝试上传，然后就失败了：

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

改用 Windows 电脑上传 sketch 数据。有位玩家在 Ubuntu 24.04 上用 Arduino IDE 1.8.19 每次都遇到这个问题；在 Windows 上用 Arduino IDE 2.x 则正常（[论坛 #70](https://github.com/makerspet/support/discussions/70)）。

### Serial Monitor 打印乱码

- 把 Serial Monitor 设为 115200 波特率。
- 按 ESP32 的 EN（复位）键。刚上传完固件后经常会出现乱码。

### 支持哪些 ESP32 板子？

ESP32、ESP32-S3 和 ESP32-E。每种在固件的 [data 文件夹](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data)中都有对应的配置文件。套件的板子使用默认的 [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)。

!!! warning
    在普通 ESP32 上用 ESP32-S3 的配置（或者反过来），可能让板子每次启动都进入 WiFi 设置（AP）模式：两种配置的复位按钮 GPIO 不同，所以按钮看起来一直处于按下状态。

## B.5 WiFi 以及与运行 ROS2 的电脑的连接

### ESP32 活动 LED 的含义

| LED | 含义 |
|---|---|
| 常亮 | AP 模式：ESP32 开启自己的 `KAIA.AI` WiFi 热点用于设置 |
| 慢闪，每秒一次 | 正在连接你的 WiFi |
| 极慢闪，每 20 秒一次 | 已连上 WiFi，正在连接运行 ROS2 的电脑 |
| 快闪 | 已连上运行 ROS2 的电脑 |

### 如何重置 WiFi 配置

重新输入 WiFi 名称和密码或电脑的 IP 地址：

1. 给 ESP32 通电（USB 或电池）。
2. 按 ESP32 的复位（EN）键。
3. 在一秒之内按住 BOOT 键。LED 会非常快地闪烁。
4. 一直按住 BOOT，直到 LED 变为常亮。
5. 松开 BOOT。ESP32 会以 AP（WiFi 配置）模式重启。
6. 把手机或电脑连到 `KAIA.AI` WiFi，打开 `http://192.168.4.1`，输入你的设置并点击 **Connect**。Connect 会保存设置并重启 ESP32；没有单独的保存按钮。

!!! tip
    连接到 `KAIA.AI` 时，可以在 `http://192.168.4.1/network.yaml`（WiFi 设置）和 `http://192.168.4.1/config.yaml`（板子配置）查看 ESP32 存储的内容（[论坛 #93](https://github.com/makerspet/support/discussions/93)）。

### ESP32 连不上 WiFi

- 检查你输入的 WiFi 名称和密码。
- 你的 WiFi 必须是 **2.4 GHz**；ESP32 不支持 5 GHz。
- 按 ESP32 的复位（EN）键。如果 WiFi 配置正确，这通常有用。
- 确保你上传的是与你的板子对应的 `config.yaml`（见下一条）。
- 重置 WiFi 配置（见上文），重新输入设置。

### ESP32 总是进入 WiFi 设置：“BOOT button pressed”

ESP32 始终连不上你的 WiFi。相反，每次启动时，Serial Monitor 都显示 BOOT 键被按下，ESP32 开启 `KAIA.AI` 设置热点，尽管你根本没碰那个按键：

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

BOOT 键几乎肯定没问题。问题在于 sketch 数据里的 `config.yaml` 和你的板子不匹配。固件支持的各种板子把 BOOT 键接在不同的 GPIO 引脚上。为另一种板子写的配置指向的是你的板子没用到的引脚，固件就把这个引脚读成了一直按住的按键。

解决办法：把与你的板子匹配的配置作为 sketch 数据上传（第 3 章）。对于套件中的 Maker's Pet BDC-30P 驱动板配 Maker's Pet ESP32-E 30 针开发板，用的是默认的 [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)。

### ESP32 连上了 WiFi，但连不上运行 ROS2 的电脑

Serial Monitor 不停打印 `Connecting to Micro-ROS agent ...`，却没有 `success`。

- 确保 `kaiaai/kaiaai:iron` 容器正在运行，并且你在容器里启动了 `ros2 launch kaiaai_bringup physical.launch.py`。
- 确保机器人和电脑在同一个本地 WiFi 网络中。
- 咖啡馆、餐厅和大学的 WiFi 往往会阻止设备之间互相通信（“客户端隔离”）。用手机热点测试一下（[论坛 #69](https://github.com/makerspet/support/discussions/69)）。
- 确保电脑的防火墙接受本地的传入连接。
- 试着关闭杀毒软件。（Avast 从 2025 年 12 月起开始拦截这些端口。）
- 检查电脑的 IP 地址是否变了。如果变了，重置 WiFi 配置并输入新地址。

- 最后的办法：在 `docker run` 命令中把发布的端口绑定到电脑的 IPv4 地址。这解决了一位能 ping 通机器人的 Windows 用户的问题（[论坛 #93](https://github.com/makerspet/support/discussions/93)）：

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### 频繁出现 CRC 错误或“message(s) lost”

ROS2 输出中频繁出现 `RESULT_CRC_ERROR` 和 `N message(s) lost` 行（以及 RViz 中“queue full”造成的卡顿），几乎总是意味着 WiFi 丢包，而不是激光雷达故障。

- 让机器人和电脑靠近 WiFi 路由器。
- 使用专用的 2.4 GHz 网络，机器人运行时避免大量占用 WiFi：视频串流、大文件下载、云同步（例如 OneDrive）。
- 检查电脑的 CPU 和内存是否够用，电池电量是否不足。
- 让 ESP32 的 PCB 天线上下方几厘米内远离铜皮和其他板子，天线/USB 一端朝外。不要把 ESP32 夹在激光雷达和主板之间。最好选天线伸出板边的模块。
- 如果只有一台机器人出现这个问题，换一块确认正常的 ESP32 试试。有些模块的发射性能很差（[论坛 #47](https://github.com/makerspet/support/discussions/47)）。

### Serial Monitor 中的 Micro-ROS 错误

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

按 ESP32 的复位（EN）键。

## B.6 电脑上的 Docker 和 ROS2

### `docker run` 或 `docker pull` 失败：“error during connect”

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker 引擎没有运行。启动 Docker Desktop 后重试。

### `docker run` 失败：“Ports are not available”

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

重启你的 Windows 电脑。

### `docker run` 失败：容器名“/makerspet”已被占用

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

上次的 `makerspet` 容器仍在运行。停止它，然后重新运行 `docker run`：

```
docker container stop makerspet
```

为避免这种情况，用完后请退出容器的所有 shell，而不是直接关闭 PowerShell 窗口。

### RViz 或其他图形界面无法启动：“could not connect to display”

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

在 Windows 上，启动任何图形界面之前先启动 X 服务器。在 Ubuntu 上，检查你用的是 Ubuntu 版的 `docker run` 命令（第 8 章），而不是 Windows 版。

### X11 怎么也配不好：改用 VNC 查看图形界面

使用 VNC（例如在 Mac 上代替 XQuartz）；镜像里已经有 TigerVNC 和 Xfce。启动容器和 VNC 服务器，然后用 VNC 客户端连接 `localhost:5901`：

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### 按了 Ctrl-C 后 ROS2 命令仍不退出

在容器的另一个 Bash 窗口中，用 `ps -al` 列出进程，按 PID 用 `kill` 结束卡住的 `ros2` 和 `python3` 进程（这里是 334 和 272）：

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Windows 上 WSL2 安装失败

按照微软的 [WSL 安装说明](https://learn.microsoft.com/en-us/windows/wsl/install)和 [WSL 故障排除页面](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)操作。最后的办法是在虚拟机中运行 Ubuntu（附录 A）；ROS2 会比较卡顿。

### 重启容器时如何保留我的修改？

用镜像新建的容器会丢失在旧容器里做的修改。把正在运行的容器提交（commit）到镜像；如果想在电脑之外备份，就把它推送到你自己的 Docker Hub 仓库：

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Jazzy 镜像请用 `kaiaai/kaiaai:jazzy`。

!!! warning
    不要提交或发布包含机密信息（例如你的 WiFi 凭据）的镜像。


### 用一台电脑运行多台机器人

最简单的办法：每台机器人一个 Docker 容器，各自使用不同的 `--name` 和主机 UDP 端口。把每台机器人的 WiFi 配置指向它对应的端口：

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

如果要真正的话题命名空间，按 Turtlebot3 的方式编辑 `/ros_ws/src/makerspet_mini/config` 中的 YAML 文件（例如 [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)）。使用 Jazzy 镜像时，每个容器都有自己的网络，因此不需要 `--ipc=host`。

### 在树莓派（ARM64）上运行 ROS2 端

Docker 镜像只支持 x86-64，所以在树莓派这样的 ARM64 板子上，要直接安装 ROS2：

1. 在树莓派上安装 Ubuntu 22.04。
2. 用 [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh) 安装 ROS2 Iron（或按照 ROS2 Iron 官方的 Ubuntu 安装说明）。
3. 用 [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh) 安装 Kaia.ai 附加组件。

如果用 ROS2 Jazzy，就用 Ubuntu 24.04 以及 [`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh) 和 [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh)。

!!! note
    套件的机器人上并没有树莓派；树莓派只是代替电脑。

## B.7 激光雷达

按顺序检查：激光雷达在转，ESP32 采集到了它的数据，数据到达了 ROS2。

### 激光雷达不转

机器人连上运行 ROS2 的电脑后，激光雷达就应该开始旋转。如果没有：

- 检查激光雷达的接线。
- 检查你的型号在[支持的激光雷达型号列表](https://github.com/kaiaai/kaiaai)（英文）中。
- 确保固件和 ROS2 都配置成了你的型号（见下文）。两者默认都是 LDROBOT LD14P。

### 检查 ESP32 是否采集到激光雷达数据

激光雷达旋转时，观察 Serial Monitor 中的遥测数据。**LiDAR RPM 不能为零：**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` 表示 ESP32 没有收到激光雷达数据。检查接线和型号配置。

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    外观相似的型号不一定兼容。一位用 LDROBOT LD14（不是 LD14P）的玩家看到 `LiDAR RPM 0.00`，RViz 中也没有扫描；换成 LD14P 后就好了（[论坛 #62](https://github.com/makerspet/support/discussions/62)）。

### 检查激光雷达数据是否到达 ROS2

启动 RViz：

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

你应该能看到实时的激光雷达点。如果看不到，阅读 ROS2 终端的输出：

- 检查打印出的激光雷达型号（`LDS model ...`）。如果不是你的型号，说明 ROS2 端配置错了（见下文）。
- 查找 CRC 错误和“message(s) lost”行。不稳定的 WiFi 会导致它们（B.5），ROS2 配置中的激光雷达型号不对也会。

![打印出了预期的激光雷达型号；“message(s) lost”表示 WiFi 丢包。来自论坛 #25。](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### 使用 LD14P 以外的激光雷达

在**两个**地方修改型号：

1. **固件。**在 `config.yaml` 的 `lidar:` 部分，把除你的型号以外的所有 `model:` 行注释掉，然后重新上传 sketch 数据。启动时，Serial Monitor 应打印 `LIDAR model` 和你的型号。
2. **ROS2。**在容器中，设置 `/ros_ws/src/makerspet_mini/config/telem.yaml` 中的 `lidar_model`（例如 `3IROBOTIX-DELTA-2G`）。提交容器以保留修改（B.6）。

（[论坛 #25](https://github.com/makerspet/support/discussions/25)。）接线指南（英文）：

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G 接到 BDC-30P 的激光雷达接口。来自论坛 #25。](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![LDS02RR 接插件引脚定义。来自论坛 #45。](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Delta-2G 的 TX 输出 5 V，而不是 3.3 V。可以在 TX 上串联一个电阻（100 Ω 到 10 kΩ）（[论坛 #25](https://github.com/makerspet/support/discussions/25)）。

### 更便宜的 LDS02RR 自制转接板

如果官方 LDS02RR 转接板的运费太贵，可以按照 [LDS02RR-ADPT-V030 原理图](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf)接一块 TB6612FNG 来驱动激光雷达电机。接插件的位置在产品照片中可以看到（以及上面来自[论坛 #45](https://github.com/makerspet/support/discussions/45) 的引脚定义），所以不需要拆开外壳。转接板的生产文件（CAM/CPL）不再公开发布。

### 激光雷达 UART 用 ESP32 的哪些引脚？（ESP32-S3、WROVER）

- **ESP32-S3：**硬件串口 1，GPIO17（TX）和 GPIO18（RX）。
- **ESP32-WROVER：**GPIO16 和 GPIO17 保留给 PSRAM。把激光雷达的 TX/RX 改到 GPIO32/33。

如果激光雷达在达到转速前就关闭了（电机转速错误），调高 `scan_rpm_err_thresh`，给它留出加速的时间。

## B.8 建图和导航

### 先整理好你的场地

- 把激光雷达检测不到的物体挡起来（例如用纸板）：黑色（不反光）和透明的物体、低于激光平面的物体、非常细的物体（例如稀疏的细网）、镜子和高反光物体，以及被富含近红外光的光源（阳光、白炽灯）照射的物体。
- 机器人开不过厚地毯，也越不过高于约 5 mm（1/5″）的门槛。
- 建图时保持场景静止；不要开关门。
- 清理杂物，在障碍物之间留出充足的空间。
- 把坡道挡起来。倾斜的地面会让激光雷达的激光平面倾斜，把地图弄乱。

### “Goal Failed”错误

机器人找不到安全的路径，通常是因为障碍物靠得太近。即使不会碰到障碍物，它也会拒绝离障碍物太近的路径。

- 确保你有一张干净的地图。
- 移走障碍物，并在剩下的障碍物之间留出充足的空间。

![一张干净的地图。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

电脑太慢也可能导致导航失败。`Transform data too old when converting from odom to map` 这样的错误表示里程计处理耗时太长。关闭占用资源多的程序，或者换一台更快的电脑。

速度、膨胀半径（机器人与障碍物保持的距离）和其他设置在容器中的 `/ros_ws/src/makerspet_mini/config/navigation.yaml` 里（[GitHub 上的文件](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)）。调参可以搜索“ROS2 Nav2 tuning”；如果你找到了更好的参数值，欢迎在论坛上分享。

!!! note
    如果你改变了机器人的尺寸（你自己的设计），要在固件的 `config.yaml`、URDF 以及可能的 `navigation.yaml` 中更新尺寸（[论坛 #60](https://github.com/makerspet/support/discussions/60)）。

### 地图倾斜或变形

建图时慢慢开，直行和转弯都要慢；快速运动会让 SLAM 把地图严重扭曲。先用 `ros2 launch kaiaai_bringup monitor_robot.launch.py` 检查传感器，然后用键盘遥控驾驶来建图。从简单的房间（中间一个障碍物）开始。

如果地图恰好在机器人移动时变形，还要检查编码器校准（见下一条）。

### 地图变形，或机器人开出地图（编码器校准）

实际车轮速度很可能与指令速度不符，通常是因为 `config.yaml` 中的编码器 PPR（每转脉冲数）不对。

1. 读取实时值：

        ros2 param get /pet motor.encoder.ppr

    这些也有用：`motor.left.encoder.now`、`motor.right.encoder.now`、`motor.left.rpm.now`、`motor.right.rpm.now`、`base.wheel.diameter` 和 `base.wheel.track`。

2. 数出车轮转一整圈的编码器计数，再除以 4。固件会把配置的 PPR 乘以 4 来计入正交编码的所有边沿，所以要填 1× 的值。
3. 设置正确的 PPR 和电机实际能达到的 Max RPM，然后重新上传 sketch 数据。


### 机器人直行时扫描或地图向侧面滑动

如果机器人直行时扫描或地图跟着机器人一起滑动，而转弯看起来正常（并且里程计已校准），说明激光雷达的安装方向相对于它的 URDF 坐标系有旋转。在激光关节的 `rpy` 中加上相应的偏航（yaw）偏移；激光雷达转了 180 度安装时，加 3.14 rad。

### 导航时机器人移动太慢

导航速度由 Nav2 控制器设定，而不是键盘遥控。在 `navigation.yaml` 的 `controller_server` 部分，`FollowPath` 下：

- `max_vel_x`：最大前进速度，单位 m/s（默认 0.22），这是最主要的一项。逐步调高，例如到 0.30，并把 `max_speed_xy` 设为相同的值。
- `max_vel_theta`：最大转向速度，单位 rad/s（默认 1.0）。
- `acc_lim_x` 和 `acc_lim_theta`：可以调高，以便更快达到目标速度。

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml) 中列出的传动系统上限是 `max_lin_vel: 0.4` m/s 和 `max_ang_vel: 7.72` rad/s（针对 200 RPM 电机，降额到 90%），所以要让 `max_vel_x` 明显低于 0.4。速度越高，规划器的反应时间越短，所以要小幅调高并测试。

修改后重启导航的 launch。要保留修改，用你运行的镜像的标签提交容器：

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### 机器人发出咔哒的敲击声

如果零件是你自己 3D 打印的，打印万向轮时在切片软件中把 **Seam Position**（接缝位置）设为 **Random**，否则接缝会让它发出敲击声。车轮也这样设置，否则机器人可能会轻微晃动（附录 D）。

## B.9 Serial Monitor 输出参考

### 正常启动：已连上 WiFi 和运行 ROS2 的电脑

正常工作的机器人复位后的输出（省略了 boot ROM 的行）：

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

这段输出是在 USB 供电、电池关闭时记录的，所以电压约 1 V，激光雷达转速为零。打开电池后，应该看到你的电池电压和不为零的激光雷达转速（B.7）。

输出停在哪里，就告诉你该查哪里：

- 停在 `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`：WiFi 设置模式。连接 `KAIA.AI` 并完成配置（B.5）。
- 反复打印 `Connecting to WiFi ...`：见“ESP32 连不上 WiFi”（B.5）。
- 反复打印 `Connecting to Micro-ROS agent ...`：见“ESP32 连上了 WiFi，但连不上运行 ROS2 的电脑”（B.5）。

### 固件已上传，但没有 sketch 数据

套件的 ESP32-E 会打印：

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

上传 sketch 数据（第 3 章）。
