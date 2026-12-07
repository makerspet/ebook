# 4. 遥控机器人，给你家建图

视频（英文）：[Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

本章中，你用电脑键盘遥控机器人在家里四处行驶，ROS2 根据激光雷达的扫描数据构建地图，然后你把地图保存到电脑上。下一章，机器人会用这张地图自己行驶。

你需要一台已组装、已烧录并已联网的机器人（第 1–3 章），以及 Windows 电脑上的 Docker Desktop、VcXsrv 和 PowerShell。给一两个房间建图大约需要 15–30 分钟。

![机器人用激光雷达给房间建图，然后依靠这张地图自己行驶。](yt:7uo4BGxWHCA@0:05)

## 布置你的场地

激光雷达只能看到激光高度上一个很薄的水平切面，所以有些东西它看不见。

!!! update "视频录制后的更新"
    - 把激光雷达检测不到的物体挡起来，例如用纸板：黑色（不反光）的、透明的、太低够不到激光平面的、很细或很稀疏的（细网）、被近红外光强烈照射的（阳光、白炽灯），以及镜子或高反光物体。
    - 机器人开不过厚地毯，也开不过高于约 5 mm（1/5″）的门槛。
    - 建图时保持场景静止；例如，不要开关门。
    - 清理杂物，在障碍物之间留出足够空间。
    - 把斜坡挡起来。斜坡会让激光平面倾斜，毁掉地图。

## 启动机器人软件

1. 确认 Docker Desktop 正在运行。

2. 启动 X 服务器，RViz 需要它来打开窗口：运行 XLaunch，保留 **Multiple windows**，把 **Display number** 设为 `0`，其余页面一路点 **Next**，最后点 **Finish**。它的图标会出现在系统托盘中。

    ![在 XLaunch 中把 Display number 设为 0。](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. 打开 Windows PowerShell。
4. 在 PowerShell 窗口中点一下，按 **Alt+Shift+-** 把它水平拆分。重复操作，直到有上、中、下三个窗格。

5. 在**上方**窗口中启动机器人软件：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    与第 3 章相比，这里多了 `-v c:\maps:/root/maps`，它把 Windows 上的 `C:\maps` 与容器中的 `/root/maps`（`~/maps`）共享。没有它，容器退出时 `--rm` 会删掉你的地图。

    ![启动 Docker 镜像，并共享地图文件夹。](yt:7uo4BGxWHCA@1:23)

6. 在**中间**和**下方**窗口中，打开同一个容器里的 shell：

    ```
    docker exec -it makerspet bash
    ```

    每个窗口都会显示 `root@...:/ros_ws#` 提示符。

    ![用 docker exec 再打开两个 shell。](yt:7uo4BGxWHCA@1:30)

7. 点击启动信息中的 `https://github.com/kaiaai/kaiaai`，滚动到 **Command cheat sheets** › **Operate a physical robot**，从那里复制粘贴命令。

    ![实体机器人的命令速查表。](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## 机器人上电

1. 在**上方**窗口中，启动 ROS2 和机器人要连接的 micro-ROS agent：

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![在上方窗口中启动 ROS2 和 micro-ROS。](yt:7uo4BGxWHCA@1:52)

2. 打开机器人电源，把它放到地上。

    <div class="pair" markdown="1">
    ![打开电源开关。](yt:7uo4BGxWHCA@1:58)
    ![把机器人放到地上。](yt:7uo4BGxWHCA@2:02)
    </div>

3. 机器人连上后，上方窗口会打印它的消息，其中包括激光雷达型号。

    ![机器人已连接。](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    通过 WiFi 偶尔出现 `message(s) lost` 和 `RESULT_CRC_ERROR` 是正常的。要让它们少出现，给机器人提供较强的 WiFi 信号，并在机器人运行时让网络保持清闲：例如，不要在同一 WiFi 下的其他电脑或手机上看视频。

## 开始遥控和建图

1. 在**下方**窗口中启动键盘遥控：

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![在下方窗口中启动键盘遥控。](yt:7uo4BGxWHCA@2:15)

2. 在**中间**窗口中，启动带 SLAM（同步定位与建图）的 Nav2 和 RViz：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![在中间窗口中启动建图。](yt:7uo4BGxWHCA@2:27)

3. 几秒后 RViz 打开，地图开始成形。

    ![地图在机器人周围开始成形。](yt:7uo4BGxWHCA@2:38)

!!! note
    命令参考中，“Create a map while driving manually”下面还列出了 `ros2 launch kaiaai_bringup cartographer.launch.py`。视频中用的是 `navigation.launch.py slam:=True`。

## 四处行驶，给你家建图

1. 在**下方**窗口中点一下，让它接收你的按键。
2. 驾驶机器人：

    | 按键 | 作用 |
    |---|---|
    | `w` / `x` | 增大 / 减小线速度（前进） |
    | `a` / `d` | 增大 / 减小角速度（转向） |
    | `s` | 保持直行 |
    | `CAPS` | 大步长 |
    | `Space` | 强制停止 |
    | `CTRL-C` | 退出 |

    按键按档位改变速度；机器人会一直动，直到你改变速度或按 `Space`。

    ![遥控按键。](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. 尽量开慢。视频中用的是 0.05 m/s 和 0.2 rad/s，从静止开始按一两下键即可。

    ![开慢一点，地图更好。](yt:7uo4BGxWHCA@2:53)

4. 走遍每个房间，沿着墙走、绕着家具转，直到地图没有空缺。

    ![机器人探索时地图逐渐扩大（16 倍速）。](yt:7uo4BGxWHCA@3:10)

!!! update "视频录制后的更新"
    **地图歪斜或变形？**慢慢开、慢慢转；快速运动会让 SLAM 严重歪斜。用 `ros2 launch kaiaai_bringup monitor_robot.launch.py` 检查传感器，并先从简单的房间开始（中间只有一个障碍物）。

    **地图变形，或机器人偏离地图？**很可能是车轮速度与指令不符，通常是因为 `config.yaml` 中的编码器 PPR（每转脉冲数）不对。用 `ros2 param get /pet motor.encoder.ppr` 读出它。要测量它，数出车轮转一圈的编码器计数，再除以 4（固件会把 PPR 乘以 4 来计算正交编码的边沿）。设置正确的 PPR 和能达到的 Max RPM，然后重新上传 sketch 数据。

    **直行时扫描图横向滑动？**如果旋转看起来正常，里程计也已校准，那就是激光雷达的安装方向相对它的 URDF 坐标系转了一个角度。把偏航角偏移加到激光雷达关节的 rpy 上；如果激光雷达装反了 180°，加 3.14 rad。

## 保存地图并关闭

1. 在**下方**窗口中点一下，按 **Ctrl+C** 停止遥控。

2. 在同一个窗口中保存地图：

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    这会把 `map.pgm`（图像）和 `map.yaml`（分辨率和原点）写入 `C:\maps`。等待 `Map saved successfully` 出现。

    ![保存地图。](yt:7uo4BGxWHCA@4:23.5)

    ![Map saved successfully。](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. 在中间和上方窗口中按 **Ctrl+C**，等待进程结束。

    ![用 Ctrl+C 结束所有任务。](yt:7uo4BGxWHCA@4:30)

4. 在每个 shell 中输入 `exit`，然后关闭 PowerShell。
5. 关闭机器人电源。

!!! update "视频录制后的更新"
    `--rm` 会丢弃在容器内所做的改动（你的地图安全地保存在 `C:\maps` 中）。要保留其他改动，例如编辑过的配置文件，请在退出容器*之前*，从另一个 PowerShell 窗口提交正在运行的容器：

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    不要提交或发布含有 WiFi 密码等机密信息的镜像。

## 查看地图

1. 打开文件资源管理器，在地址栏中输入 `C:\maps`。

    ![在文件资源管理器中进入 C:\maps。](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm 和 map.yaml。](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. 用能打开 PGM 的看图软件打开 `map.pgm`：可以像视频中那样用 Windows 版 GIMP（https://www.gimp.org/downloads/），也可以用更轻量的 XnView。白色是空闲区域，黑色是障碍物，灰色是未探索区域。

    ![GIMP 中的地图。](yt:7uo4BGxWHCA@5:12)

3. 如果地图看起来是旋转的，在 GIMP 中用 **View › Flip & Rotate › Rotate 90° counter-clockwise**（或合适的那一项）。这只旋转视图，不改文件。

    ![在 GIMP 中旋转视图。](yt:7uo4BGxWHCA@5:18)

!!! tip
    不要编辑后再另存 `map.pgm`。下一章机器人会把它和 `map.yaml` 一起使用。

干净的地图墙壁笔直、轮廓闭合、杂点很少。如果你的地图乱得多，就清理杂物、开得更慢，重新建图。

![一张干净的地图。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

下一步：让机器人依靠这张地图自己行驶。
