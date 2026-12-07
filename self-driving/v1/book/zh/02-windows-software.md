# 2. 在 Windows 电脑上安装软件

视频（英文）：[Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

本章分两部分。第一部分，安装带 ESP32 工具链的 Arduino IDE 和机器人固件，并检查固件能否编译。第二部分，安装电脑端控制机器人的软件：ROS2 运行在 Linux 上，所以你要安装 WSL2、Docker Desktop、X 服务器（用来显示 Linux 图形界面程序）和 PowerShell，然后下载机器人软件镜像。

你需要一台至少 8 GB 内存、能上网的 Windows 10（或更新版本）电脑，暂时不需要机器人。下载量很大，中间还要重启几次。

!!! note
    如果用 Ubuntu Linux，请直接跳到第 8 章。如果只做仿真（第 6 章），跳过 Arduino 部分：安装 WSL2、Docker Desktop、X 服务器和 PowerShell，并下载 Docker 镜像。

!!! tip "用哪个 Arduino IDE？"
    Arduino IDE 2.x 和 1.8.19 都可以。我推荐 **1.8.19**：它久经考验，而且已经冻结，不会再变；而 2.x 给我带来过一些麻烦。本章先讲 2.x，再讲 [1.8.19](#if-you-prefer-arduino-ide-1-8-19)。

## 安装 Arduino IDE 2

1. 在 arduino.cc 上打开 **Software**，在 **Arduino IDE 2.x** 下下载第一个 **Windows** 选项（Win 10 and newer, 64 bits）。视频中用的是 Arduino IDE 2.3.4。
   ![Arduino IDE 2 的下载选项。](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. 运行安装程序，接受默认设置，然后启动 IDE。如果 Windows 防火墙询问，点击 **Allow**（允许）。

## 添加 Espressif ESP32 工具链

机器人的大脑是一块 ESP32，所以 IDE 需要 Espressif 的 ESP32 编译器和 SDK。

1. 打开 **File → Preferences**（文件 → 首选项）。在 **Additional boards manager URLs** 中粘贴下面这个网址，然后点击 **OK**：

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences：粘贴 Espressif 网址并点击 OK。](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. 打开 **Tools → Board → Boards Manager**（开发板管理器）。
3. 搜索 `Espressif`。在 **esp32 by Espressif Systems** 中选择版本 **2.0.17**（不要选最新版），点击 **INSTALL**。然后关闭 IDE。
   ![选择版本 2.0.17。](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "视频录制后的更新"
    请使用 ESP32 开发板支持包 **2.0.17**：

    - 不要用 **2.0.15**：它的 HardwareSerial 有问题，固件能编译，但激光雷达没有数据。2.0.16 或更新版本可以用，推荐 2.0.17。
    - 不要用 **3.x**：它删除了固件要用的 `ledcAttachPin`/`ledcSetup`。

## 下载机器人固件项目 {: #download-the-robot-firmware-project }

1. 打开 [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)，点击 **Releases**。
   ![kaiaai/firmware 仓库；Releases 在右侧。](yt:IOQBNl0O_tI@1:34)
2. 在最新的发布版本中展开 **Assets**，下载 **Source code (zip)**。
   ![下载 Source code (zip)。](yt:IOQBNl0O_tI@1:38)
3. 打开 ZIP 文件（写作本书时是 `firmware-0.8.6.zip`），进入其中的 `firmware-*` 文件夹。里面有 `.arduinoIDE`、`kaiaai-esp32`、`libraries`、`tools` 和几个文件。
   ![firmware-* 文件夹里的内容。](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. 把该文件夹里的**全部内容**复制到你的 Arduino sketch 文件夹，通常是 `Documents\Arduino`。这样就装好了固件项目，以及它所需库的已测试版本。
   ![把全部内容复制到 sketch 文件夹。](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    你的 sketch 文件夹显示在 **File → Preferences** 的 **Sketchbook location** 中。如果用了 OneDrive，它可能在 OneDrive 下面，就像视频里那样。

## 安装 Arduino IDE 插件

`arduino-spiffs-upload` 插件之后用来把机器人的配置文件上传到 ESP32。

1. 在 ZIP 里进入 `.arduinoIDE`，再进入 `plugins`。
2. 把里面的全部内容复制到你的 Arduino IDE 插件文件夹（如果没有就新建）：

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    把 `YourUserName` 换成你的 Windows 用户名。

    ![把 arduino-spiffs-upload-1.1.5.vsix 复制到你的 .arduinoIDE\plugins 文件夹。](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## 编译固件

1. 启动 Arduino IDE。如果它提示更新库或开发板，点击 **LATER**。新版本可能导致编译失败。
   ![遇到更新提示时点击 LATER。](yt:IOQBNl0O_tI@2:20)
2. 打开 **File → Open**，从 sketch 文件夹中打开 `kaiaai-esp32` sketch。
3. 点击开发板选择框，选择 **Select other board and port**，搜索 `doit`，选中 **DOIT ESP32 DEVKIT V1**，点击 **OK**。编译不需要选择端口。
   ![选择 DOIT ESP32 DEVKIT V1。](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. 点击 **Verify**（对勾图标）。编译可能需要几分钟，结束时应该没有错误，并显示内存使用摘要。
   ![固件编译成功。](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "视频录制后的更新"
    Arduino IDE 2.x 的 Library Manager（库管理器）可能会悄悄用其他作者的同名库替换自带的 `MotorController` 和 `PID` 库，导致 `use of deleted function MotorController()` 或 `ledcAttachPin was not declared` 之类的错误。为避免这种情况，把 `Documents\Arduino\libraries` 中的 kaiaai 库改名（例如改成 `MotorController_kaia`）。

!!! tip "编译错误：`#error This code runs on ESP32`"
    没有选择 ESP32 开发板。按第 3 步选择。如果列表里没有 ESP32 开发板，先添加 Espressif 工具链。

## 如果你更喜欢 Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

用它代替 IDE 2；否则跳到[安装 Windows WSL2](#install-windows-wsl2)。

1. 在 arduino.cc 的 **Software** 页面，在 **Legacy IDE (1.8.X)** 下下载 Windows 版 **Arduino IDE 1.8.19**（Win 7 and newer）。安装并启动。
   ![Legacy IDE 部分中的 Arduino IDE 1.8.19。](yt:IOQBNl0O_tI@2:56)
2. 在 **File → Preferences** 中，把同一个 Espressif 网址粘贴到 **Additional Boards Manager URLs**。在 **Tools → Board → Boards Manager** 中搜索 `esp32`，选择 **esp32 by Espressif Systems** 的版本 **2.0.17**，点击 **Install**。

<div class="pair" markdown="1">
![IDE 1.8.19 中的 File → Preferences。](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager：esp32 2.0.17。](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. 按[下载机器人固件项目](#download-the-robot-firmware-project)中的方法，把固件项目复制到 `Documents\Arduino`。在 IDE 1.8.19 中，复制过去的 `tools` 文件夹会添加 **Tools → ESP32 Sketch Data Upload** 菜单；跳过插件那一步。
4. 打开 **File → Open**，打开 `Documents\Arduino\kaiaai-esp32`。
5. 打开 **Tools → Board → ESP32 Arduino**，选择 **ESP32 Dev Module**。
   ![选择 ESP32 Dev Module。](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. 点击 **Verify**。可能需要几分钟，结束时应该没有错误。
   ![在 Arduino IDE 1.8.19 中编译。](yt:IOQBNl0O_tI@4:16)

## 安装 Windows WSL2 {: #install-windows-wsl2 }

控制机器人的软件 ROS2 运行在 Linux 上。WSL2（Windows Subsystem for Linux，适用于 Linux 的 Windows 子系统）让你在 Windows 电脑上运行 Linux。

1. 点击 **Start**（开始），输入 `cmd`，在 **Command Prompt**（命令提示符）上选择 **Run as administrator**（以管理员身份运行）。
   ![以管理员身份运行命令提示符。](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. 运行下面的命令，等它报告成功：

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 已安装；重启电脑完成安装。](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. 重启电脑。

!!! update "视频录制后的更新"
    如果 WSL2 安装失败，按照 learn.microsoft.com 上微软的 WSL 安装和故障排除说明操作。最后的办法是在虚拟机中运行 Ubuntu（附录 A），不过根据我的经验，这样 ROS2 会比较卡。

## 安装 Docker Desktop

Docker 能一次性安装并运行一大套机器人软件。

1. 打开 docs.docker.com/desktop/install/windows-install/，下载 **Docker Desktop for Windows - x86_64**（适用于常见的 Intel 或 AMD 电脑）。
   ![下载 x86_64 安装程序。](yt:IOQBNl0O_tI@4:54)
2. 运行 `Docker Desktop Installer.exe`，保持勾选 **Add shortcut to desktop**，点击 **OK**。
3. 出现 **Installation succeeded** 时，点击 **Close and restart**。
   ![点击 Close and restart。](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop 个人使用免费；较大企业的商业使用需要付费订阅。

## 安装 X 服务器

X 服务器把 Linux 机器人软件的图形界面（例如地图视图）显示在你的 Windows 桌面上。视频中使用的是 VcXsrv。

1. 打开 [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/)，点击 **Download**。
   ![从 SourceForge 下载 VcXsrv。](yt:IOQBNl0O_tI@5:34)
2. 运行 `vcxsrv` 安装程序，使用默认组件和安装文件夹。

## 启动 Docker Desktop 和 X 服务器

1. 从桌面图标启动 **Docker Desktop**。不需要账号：在登录界面和问卷上点击 **Skip**。Docker Engine 启动后关闭窗口即可；引擎会继续在后台运行。

![Docker Engine 正在启动。](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. 从桌面启动 **XLaunch**。在 **Display settings** 中把 **Display number** 设为 `0`（零），保持 **Multiple windows**，点击 **Next**。其余保持默认，点击 **Finish**。
   ![把 Display number 设为 0。](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    每次重启电脑后，都要在打开任何机器人图形界面之前先启动 X 服务器。如果 RViz 或其他 ROS2 图形界面报错 `could not connect to display`，说明 X 服务器没有运行。

## 安装 PowerShell

你将在 PowerShell 中输入机器人的 Docker 命令。

1. 打开 [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell)，点击 **Releases**。
   ![打开 PowerShell 的发布页面。](yt:IOQBNl0O_tI@6:22)
2. 在最新发布版本的 **Assets** 中下载 `PowerShell-<version>-win-x64.exe`（视频中是 `PowerShell-7.5.0-win-x64.exe`）。
   ![下载 win-x64.exe 文件。](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. 运行安装程序。
4. 点击 **Start**，输入 `powershell`，启动 **PowerShell 7 (x64)**。把它固定到任务栏。
   ![PowerShell 7 (x64)，不是旧版的 Windows PowerShell。](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## 下载机器人软件镜像

1. 确认 Docker Desktop 正在运行。
2. 在 PowerShell 中输入：

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![在 PowerShell 中运行 docker pull。](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. 镜像很大。下载完成后，PowerShell 显示 `Status: Downloaded newer image for kaiaai/kaiaai:iron`。
   ![镜像已下载完成。](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` 失败，提示 `error during connect`"
    类似这样的错误：

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    说明 Docker 引擎没有运行。启动 Docker Desktop，等引擎启动后重试。

!!! update "视频录制后的更新"
    另外也有 ROS2 Jazzy 镜像 `kaiaai/kaiaai:jazzy`。本书使用 Iron 镜像 `kaiaai/kaiaai:iron`。

软件已经装好。接下来，你将上传固件并完成机器人上电调试。
