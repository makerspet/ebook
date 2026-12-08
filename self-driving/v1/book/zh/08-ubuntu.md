# 8. 改用 Ubuntu 电脑

视频（英文）：[Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

本章在运行 **Ubuntu 22.04** 的电脑上重复第 2 章和第 3 章的内容。不同之处在于：你要给自己的用户开放串口权限，安装 ESP32 上传工具需要的两个 Python 组件，用 Docker Engine 代替 Docker Desktop，并把你的 X11 显示共享给容器，而不是运行 X 服务器。与 Windows 相同的步骤从简，并指回第 3 章。

留出大约一小时，另加下载 Docker 镜像的时间。你需要组装好的机器人、一根连接 ESP32 的 USB 数据线和一个 2.4 GHz WiFi 网络。

![在 Ubuntu 22.04 上安装软件并完成上电调试。](yt:fHPyjVdTNg4@0:21)

## 安装 Arduino IDE 1.8.19

1. 在 arduino.cc 上点击 **Software**，向下滚动到 **Legacy IDE (1.8.X)**，下载 **Linux 64 bits** 版的 **Arduino IDE 1.8.19**。（点 **Just download** 可跳过捐赠。）

   ![下载 64 位 Linux 版的 Legacy IDE 1.8.19。](yt:fHPyjVdTNg4@0:38)

2. 打开终端：点击 **Apps** 网格，输入 `terminal`，右键点击 Terminal 图标，选择 **Add to Favorites**（添加到收藏夹）。
3. 解压压缩包（按 **Tab** 键可补全文件名）：

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![解压 Arduino 压缩包。](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. 运行安装脚本。它会安装到整个系统，所以会要求输入密码：

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![安装脚本以“done!”结束。](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. 在 **Apps** 中把 **Arduino IDE** 添加到收藏夹，然后启动它。

## 添加 ESP32 工具链

与第 3 章相同。

1. 在 **File → Preferences** 中，把下面这行粘贴到 **Additional Boards Manager URLs**：

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![添加 Espressif 开发板网址。](yt:fHPyjVdTNg4@1:58)

2. 在 **Tools → Board → Boards Manager**（开发板管理器）中，把 **Type** 设为 **Contributed**，找到 **esp32 by Espressif Systems**，选择 **2.0.17**，点击 **Install**。

   ![安装 esp32 2.0.17 版。](yt:fHPyjVdTNg4@2:12)

3. 选择 **Tools → Board → ESP32 Arduino → ESP32 Dev Module**。

   ![选择 ESP32 Dev Module。](yt:fHPyjVdTNg4@2:25)

!!! update "视频录制后的更新"
    请停留在 ESP32 开发板支持包 **2.0.17**。2.0.15 的 HardwareSerial 有问题：固件能编译，但激光雷达没有数据。3.x 删除了固件需要的 `ledcAttachPin`/`ledcSetup`。

## 开放串口权限并安装 pyserial

在 Ubuntu 上，只有 `dialout` 组的成员才能打开串口，而且 ESP32 上传工具（`esptool.py`）需要两处 Python 修正。

1. 把你的用户加入 `dialout` 组（视频中 `YOUR_USERNAME` 是 `ilia`）：

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **重启电脑**，让组成员身份生效。

3. 安装 pip 和 Python 串口库：

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial 已安装。](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   提示 `pyserial-miniterm` 和 `pyserial-ports` 不在 PATH 中的警告可以忽略，Arduino IDE 用不到它们。

!!! tip "上传失败：“No module named 'serial'”"
    没有 pyserial 时，上传会以 `ModuleNotFoundError: No module named 'serial'` 和 `Error compiling for board ESP32 Dev Module.` 结束。运行上面两条命令后重新上传。

## 下载固件并复制到 sketchbook

1. 在 [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) 上点击 **Releases**，展开最新版本下的 **Assets**，下载 **Source code (tar.gz)**。

   ![下载最新版固件。](yt:fHPyjVdTNg4@3:21)

2. 解压后把其中的内容复制到你的 sketchbook 文件夹 `~/Arduino`。视频用的是 0.8.4 版，请换成你下载的文件的版本号：

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` 应列出 `kaiaai-esp32`（sketch）、`libraries`、`LICENSE`、`README.md` 和 `tools`。`tools` 里包含用于 **ESP32 Sketch Data Upload** 的 **ESP32FS** 插件，所以和 Windows 不同，你不必另装 SPIFFS 插件。

3. ESP32 上传工具调用的是 `python`，但 Ubuntu 22.04 只有 `python3`。建立链接：

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![固件已复制，python 链接已建立。](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` 表示链接已经存在（例如来自 `python-is-python3`），跳过这一步即可。

## 上传固件

1. 重启 Arduino IDE，让它加载新的库和 ESP32FS。
2. 打开 `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino`（**File → Open**）。
3. 插上机器人**之前**，先记下 **Tools → Port** 中的端口。我的电脑上只有 `/dev/ttyS0`，这是电脑自带的串口。

   ![插上之前，只列出 /dev/ttyS0。](yt:fHPyjVdTNg4@4:23)

4. 在机器人电源开关处于 **OFF** 时插上 ESP32。
5. 在 **Tools → Port** 中选择新出现的端口，通常是 `/dev/ttyUSB0`。

   ![选择 /dev/ttyUSB0。](yt:fHPyjVdTNg4@4:39)

    !!! tip
        也可以在插上前后各运行一次 `ls /dev/ttyUSB*`，新出现的那一项就是你的机器人。

6. 点击 **Upload**。输出中出现 `Connecting....` 时，按住 **BOOT** 键 3–5 秒。

   ![IDE 连接时按住 BOOT 3–5 秒。](yt:fHPyjVdTNg4@4:50)

## 上传配置数据

sketch 的 `data` 文件夹里存放着 YAML 文件，描述板子的 ESP32 引脚和机器人的属性（底盘和车轮直径、轮距、电机类型、编码器脉冲数等）。

1. 按 **Ctrl+K**（**Sketch → Show Sketch Folder**），打开 `data` 文件夹。
2. 保留与你的板子和机器人对应的 YAML 文件，删除其他 `config*.yaml` 文件。对于 BLD-120MM-PACK（Mini 车身，BDC-30P 板），保留 `config_mini_bdc_30p.yaml`。

   ![保留 config_mini_bdc_30p.yaml。](yt:fHPyjVdTNg4@5:12)

3. 把它重命名为 `config.yaml`。

   ![重命名为 config.yaml。](yt:fHPyjVdTNg4@5:22)

4. 拔下 ESP32 再重新插上。
5. 选择 **Tools → ESP32 Sketch Data Upload**，连接时按住 **BOOT** 3–5 秒。

   ![Tools → ESP32 Sketch Data Upload。](yt:fHPyjVdTNg4@5:41)

6. 上传完成后，拔下 ESP32 再重新插上。

!!! update "SPIFFS 在 Ubuntu 上上传失败"
    Ubuntu 上的 SPIFFS 插件有时会生成镜像（`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`），然后不尝试上传就打印 `SPIFFS Upload failed!`。遇到这种情况，先用一台 Windows 电脑上传一次数据（第 3 章），之后继续用 Ubuntu。

## 配置机器人的 WiFi

1. 以 **115200** 波特率打开 **Tools → Serial Monitor**（串口监视器）。你应该看到固件版本、`SPIFFS mounted successfully`、`/config.yaml found; loaded OK` 和 `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`。
2. 复制电脑的 IP 地址（注意是大写的 `I`）：

    ```bash
    hostname -I
    ```

   ![WiFi 设置就绪（上）；电脑的 IP 地址（下）。](yt:fHPyjVdTNg4@6:21)

    !!! note
        如果打印出多个地址（其中一个可能属于 Docker），用你家庭网络的那个，例如 `192.168.1.x`。

3. 把电脑连到 **KAIA.AI** WiFi 网络。
4. 在浏览器中打开 `http://192.168.4.1`，输入你的 2.4 GHz **SSID 2.4GHz** 和 **WiFi Password**，把电脑的 IP 粘贴到 **Local PC IPv4**，点击 **Connect**。

   ![Kaia.ai Robot Configurator 页面。](yt:fHPyjVdTNg4@6:51)

5. 把电脑重新连回你的本地 WiFi。
6. 在 Serial Monitor 中，机器人打印 `Connecting to WiFi ...`；如果一直卡住，按 **EN**（复位）键。连上后，它会加载 `/network.yaml`，打印板子和激光雷达型号，并反复打印带有你电脑 IP 的 `Connecting to Micro-ROS agent 192.168.1.139 ...`。这是正常的：ROS2 还没有运行。

   ![机器人连上了你的 WiFi 网络。](yt:fHPyjVdTNg4@7:28)

## 安装 Docker Engine

1. 打开 Docker 的 [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) 页面。
2. 在 **Install using the apt repository** 下，复制第 1 步（*Set up Docker's apt repository*），在终端中运行。请从 Docker 的页面复制，因为他们会更新它。

   ![从 Docker 的页面复制第 1 步。](yt:fHPyjVdTNg4@7:51)

3. 运行第 2 步（*Install the Docker packages*）。录制视频时它是：

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![安装 Docker 软件包。](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. 测试一下，你应该看到 **Hello from Docker!**：

    ```bash
    sudo docker run hello-world
    ```

   ![Docker 已安装。](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    这里的每条 `docker` 命令都以 `sudo` 开头。想去掉它，见 Docker 的 [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/)（英文）。

## 下载机器人软件镜像

1. 打开 [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) 并停在 **Launch ROS2/Kaia.ai (Docker only)** 部分；其中 `# Ubuntu` 下的几行就是下面的命令。
2. 拉取镜像（几 GB）：

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![拉取 kaiaai/kaiaai:iron。](yt:fHPyjVdTNg4@8:54)

## 安装 Terminator

**Terminator** 能把一个窗口分成你需要的三四个 shell。

1. 安装它：

    ```bash
    sudo apt install terminator
    ```

   ![安装 Terminator。](yt:fHPyjVdTNg4@9:13)

2. 把 **Terminator** 添加到收藏夹，然后启动它。
3. 按 **Ctrl+Shift+O**（或右键点击，选 **Split Horizontally**）把它分成两个窗格。

   ![Ctrl+Shift+O 拆分窗口。](yt:fHPyjVdTNg4@9:37)

## 启动机器人软件

1. 在**上方**窗格中启动容器（第 3 章 `docker run` 的 Ubuntu 版本）：

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   与 Windows 相比：

   - `-v ~/maps:/root/maps` 把地图存到 `~/maps`，而不是 `c:\maps`。
   - `-p 8888:8888/udp` 是机器人的 micro-ROS agent 端口；`-p 4430:4430/tcp` 是与 Windows 上相同的额外端口。
   - `-e DISPLAY`、`-e QT_X11_NO_MITSHM=1` 以及 `/tmp/.X11-unix` 和 `${XAUTHORITY}` 两个卷让 RViz 直接在你的桌面上绘制，因此不需要 X 服务器。

2. 在**下方**窗格中，在容器里打开第二个 shell：

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![两个窗格都处于容器提示符 root@...:/ros_ws#。](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## 机器人上电调试

从这里开始，一切都和第 3 章一样。

1. 在上方窗格中启动上电调试：

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROS agent 在 8888 端口启动。](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. 拔下 USB 线，如果之前拆下了激光雷达就把它装回去，然后打开机器人电源（**ON**）。

3. 机器人连接上来，上方窗格打印遥测数据，激光雷达开始旋转。

   ![机器人连接后激光雷达开始旋转。](yt:fHPyjVdTNg4@10:41)

    !!! note
        偶尔出现的 `1 message(s) lost` 和 `RESULT_CRC_ERROR` 行是丢失的 WiFi 数据包，无害。如果它们不停刷屏或 RViz 卡住，见附录 B 的“频繁出现 CRC 错误”。

4. 在下方窗格中启动键盘遥控：

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** 前进，**x** 后退，**a** 和 **d** 左转和右转，**空格**停止。

   ![下方窗格中的键盘遥控。](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## 可视化机器人

1. 右键点击上方窗格，选择 **Split Horizontally**，再打开一个容器 shell：

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. 启动可视化：

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![三个窗格：上电调试、监视和遥控。](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz 显示激光雷达扫描和一个红色的朝向箭头。在遥控窗格中驾驶机器人，观察扫描的变化。

   ![用 d、a 和空格驾驶时的 RViz。](yt:fHPyjVdTNg4@11:44)

## 关闭

1. 关闭 RViz。
2. 在每个窗格中按 **Ctrl+C**。
3. 在上方窗格中输入 `exit`。`--rm` 会删除容器并结束其他 shell。关闭 Terminator。

   ![在每个窗格中按 Ctrl+C，然后在上方窗格中输入 exit。](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

下次只需启动容器，运行 `physical.launch.py`，再打开机器人电源。在后面的章节中，凡是出现 Windows 版 `docker run` 的地方，都改用本章的 `sudo docker run`。

!!! tip "在 Ubuntu 上建图"
    保存到容器中 `/root/maps` 的地图会出现在你电脑的 `~/maps` 中。仿真时去掉 `-p 4430:4430/tcp`：

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## 其他方案

**不用 Docker 的 ROS2。**在 Ubuntu 22.04 上，用 [github.com/kaiaai/install](https://github.com/kaiaai/install) 中的两个脚本安装 ROS2 Iron 和 Kaia.ai 功能包。用你的普通用户运行它们，需要 `sudo` 时它们会要求输入密码：

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

凡是本章运行 `sudo docker exec -it makerspet bash` 的地方，改为打开一个普通终端。

**ROS2 Jazzy。**Jazzy 镜像 `kaiaai/kaiaai:jazzy` 在 Linux 上用 `start_jazzy.sh` 启动：

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

不用 Docker 时，在 Ubuntu 24.04 上：

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy 镜像：只要用 --net=host，就加上 --ipc=host"
    Jazzy 镜像通过共享内存传递 ROS2 消息，而 `start_jazzy.sh` 使用了 `--net=host`。在你自己带 `--net=host` 的 `docker run` 中，要加上 `--ipc=host`。否则，容器外的 ROS2 节点（在你的电脑上或另一个 `--net=host` 容器中）能看到它的话题，却收不到任何消息。容器内的节点以及机器人则两种情况下都能正常工作。

**树莓派和其他 ARM64 板子。**Docker 镜像只支持 x86-64。在树莓派上安装 Ubuntu 22.04，然后运行上面两个 Iron 脚本（或按照 ROS2 Iron 官方的 Ubuntu .deb 安装说明）。如果用 Jazzy，就用 Ubuntu 24.04 和两个 Jazzy 脚本。

**在 Windows 虚拟机中运行 Ubuntu。**如果 WSL2 用不了，你可以在 Ubuntu 22.04 虚拟机中按本章操作。我不推荐这样做：根据我的经验，虚拟机会让 ROS2 变得卡顿。你也可以在 Windows 上上传固件（第 3 章），只在虚拟机中运行 ROS2。
