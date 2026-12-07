# 附录 A. 在 Windows 虚拟机中运行 Ubuntu

视频（英文）：[How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "仅在 WSL2 装不上时使用"
    我不推荐这种方法：根据我的经验，虚拟机会让 ROS2 变得卡顿。能用 WSL2 就用 WSL2。

这里你将用个人免费使用的 VMware Workstation Player 创建一个虚拟机（VM），并在其中安装 Ubuntu 22.04。然后继续看第 8 章，所有命令都在虚拟机中运行。你也可以把 Arduino IDE 留在 Windows 上（第 2 章），不必装进虚拟机。

你需要大约 50 GB 的可用磁盘空间，以及足够的内存，至少能分给虚拟机 4 GB；电脑有 16 GB 内存会比较宽裕。

## 安装 VMware Workstation Player

1. 下载 Windows 版 VMware Workstation 安装程序。它现在对个人、教育和商业用途都免费，无需许可证密钥。视频中用的是 VMware Player 17.6.3。

    !!! tip "从哪里下载"
        我从 TechSpot 下载的体验不错（搜索“VMware Workstation TechSpot”）。也可以直接从 Broadcom 下载，但需要 Broadcom 账号，根据我的经验比较麻烦。

2. 运行安装程序，接受许可协议，点击 **Next**。
3. 在 **Custom Setup** 页面，保留默认文件夹（`C:\Program Files (x86)\VMware\VMware Player\`）并保持勾选 **Add VMware Workstation console tools into system PATH**。点击 **Next**。

    ![Custom Setup 页面。](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. 在 **User Experience Settings** 页面，按你的意愿选择更新和 Customer Experience 选项，点击 **Next**。

5. 保留快捷方式，点击 **Next**，然后点 **Install**。

## 下载 Ubuntu 22.04

1. VMware 安装的同时，搜索“Ubuntu 22.04 download”，进入 `releases.ubuntu.com/jammy/`（录制时为 22.04.5 LTS）。
2. 在 **Desktop image** 下，点击 **64-bit PC (AMD64) desktop image**。`.iso` 文件有几 GB。

![下载 64 位桌面版镜像。](yt:q9uG86FcqVA@0:59)

!!! tip
    请下载 22.04，而不是最新版本。机器人的 ROS2 软件是为 22.04 配置的。

## 创建虚拟机

1. 启动 VMware Workstation Player，点击 **Create a New Virtual Machine**。

2. 选择 **Installer disc image file (iso)**，点击 **Browse...**，选中 Ubuntu 的 `.iso`。VMware 会识别出“Ubuntu 64-bit 22.04.5”并使用 Easy Install。点击 **Next**。

    ![选择下载好的 Ubuntu 镜像。](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. 输入你的全名、Ubuntu 用户名和密码。点击 **Next**。

    ![Easy Install Information 页面。](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. 给虚拟机命名，例如 `Ubuntu 22.04`，并把 **Location** 设在 OneDrive 之外，例如 `C:\Users\<you>\VM\Ubuntu 22.04`。点击 **Next**。

    ![给虚拟机命名，并存放在 OneDrive 之外。](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "不要把虚拟机文件放在 OneDrive 中"
        默认位置是 `...\OneDrive\Documents\Virtual Machines\`。OneDrive 会不停地备份这些巨大且不断变化的虚拟机文件，拖慢你的电脑和网络。

5. 在 **Specify Disk Capacity** 页面，我把 **Maximum disk size** 设为 `50` GB，而不是推荐的 20 GB，并选择 **Store virtual disk as a single file**。文件会按需增长。点击 **Next**。

    ![50 GB 磁盘，单个文件。](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. 在 **Ready to Create Virtual Machine** 页面，点击 **Customize Hardware...**。
7. 设置 **Memory** 和 **Processors**。我的电脑有 16 GB 内存和 8 个核心，所以分给虚拟机 8 GB（8192 MB）和 4 个核心。内存至少给 4 GB。点击 **Close**。

    ![8 GB 内存和 4 个处理器核心。](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. 保持勾选 **Power on this virtual machine after creation**，点击 **Finish**。

    ![摘要：50 GB 磁盘、8192 MB 内存、4 个 CPU 核心。](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## 在虚拟机中安装 Ubuntu

虚拟机会启动进入 Ubuntu 安装程序。

1. 选择键盘布局，点击 **Continue**。
2. 按照安装程序的提示操作。默认选项就可以；它清除的磁盘是虚拟机的虚拟磁盘，不是你的 Windows 硬盘。
3. 出现 **Installation Complete** 时，点击 **Restart Now**，然后登录。

!!! warning
    如果 Ubuntu 提示升级到 24.04，请拒绝。本书中的机器人软件需要 22.04。

## 移除不需要的硬件并设置网络

1. 关闭虚拟机：系统菜单（右上角）> **Power Off / Log Out** > **Power Off...**。
2. 如果 VMware 显示 **Removable Devices** 提示，点击 **OK**。每个 USB 设备只能连接到 Windows 或虚拟机之一，不能同时连接两者。

3. 在 VMware Workstation Player 中，右键点击你的 `Ubuntu 22.04` 虚拟机，选择 **Settings...**。

    ![打开虚拟机设置。](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. 选中并 **Remove**（移除）Easy Install 留下的设备：两个 **CD/DVD (SATA)** 光驱（Ubuntu 的 `.iso` 和 `autoinst.iso`）以及 **Floppy**（`autoinst.flp`）。

    ![移除 CD/DVD 光驱和软驱。](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. 为了让本地网络能访问虚拟机，选择 **Network Adapter**，把 **Network connection** 从 **NAT** 改为 **Bridged: Connected directly to the physical network**。保持勾选 **Replicate physical network connection state**。

    ![把网络连接设为 Bridged。](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "为什么用桥接？"
        使用 NAT 时，虚拟机藏在你电脑的 IP 地址后面。桥接则让它在你的网络上拥有自己的地址，就像一台独立的电脑。

6. 点击 **Configure Adapters**，只勾选你实际使用的物理网卡。我的电脑用 Wi-Fi，所以只保留 **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**。你的网卡名称会不同。点击 **OK**。

    ![只桥接到 Wi-Fi 网卡。](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. 点击 **OK**，启动虚拟机。

## 安装机器人软件并连接 USB 设备

继续看第 8 章，安装 Arduino、Docker 和 ROS2，所有命令都在虚拟机中运行。

插入 USB 设备（例如机器人的 ESP32 板）时，VMware 会询问把它连接到 Windows（主机）还是虚拟机。

![把 ESP32 的 CP2102 USB 转 UART 芯片连接到主机或虚拟机。](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- 如果 Arduino IDE 在 Windows 上运行，选择 **Connect to the host**。
- 如果 Arduino IDE 在虚拟机中运行，选择 **Connect to a virtual machine**（`Ubuntu 22.04`）。

在确定之前，不要勾选 **Remember my choice and do not ask again**。
