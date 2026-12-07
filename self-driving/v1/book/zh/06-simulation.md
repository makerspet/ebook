# 6. 在仿真中练习（无需机器人）

视频（英文）：[Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

配套文章（英文）：[Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

装好电脑软件后，你随时可以做本章，甚至在套件到货之前。一台仿真的 Maker's Pet Mini 机器人在 Gazebo（一款 3D 机器人仿真器）里的仿真客厅中行驶。它用仿真激光雷达“看”世界，运行的 ROS2 建图（SLAM）和导航（Nav2）软件与真机器人完全相同。你将：

1. 启动 Docker 容器和 Gazebo 仿真，
2. 用键盘驾驶机器人，
3. 启动 SLAM 和 Nav2，在 RViz 中看着地图逐渐建成，
4. 在地图上给机器人设定目标点，直到房间探索完毕，
5. 把地图保存到电脑上。

软件装好后，大约需要 15 分钟。视频是在 Windows 上录制的；配套文章中的 Ubuntu 命令也一并列出。

!!! note "事先需要准备"
    - **Windows 电脑：**WSL2、Docker Desktop、VcXsrv X 服务器（XLaunch）、Windows PowerShell 和 `kaiaai/kaiaai:iron` Docker 镜像，按第 2 章安装。
    - **Ubuntu 电脑：**Docker Engine、Terminator 和 `kaiaai/kaiaai:iron` 镜像，按第 8 章安装。
    - 无论哪种，都跳过 Arduino 和固件步骤。
    - 可选：[XnView](https://www.xnview.com/)（或任何能看 `.pgm` 的软件），用来查看保存的地图。

## 启动 Docker、X 服务器和 PowerShell（Windows）

1. 启动 **Docker Desktop**，等它完成“Starting the Docker Engine…”。
2. 在 **Images** 选项卡中，确认列出了标签为 `iron` 的 `kaiaai/kaiaai`。如果没有，按第 2 章拉取。

![Docker Desktop 正在运行，并有 kaiaai/kaiaai:iron 镜像。](yt:7RVY4gUWgz4@0:32)

3. 启动 **XLaunch**。保留 **Multiple windows**，把 **Display number** 设为 `0`（不是默认的 `-1`），然后按第 2 章完成向导。Gazebo 和 RViz 的窗口会显示在这个 X 服务器上。

![在 XLaunch 中把显示编号设为 0。](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. 启动 **Windows PowerShell**。

!!! tip
    下面的 `docker run` 命令把 `C:\maps` 以 `/root/maps` 的路径与容器共享，所以你在 Docker 中保存的地图会出现在电脑上。

## 启动 Docker 容器

1. 在 PowerShell 中启动容器（从配套文章中复制命令，以免打错）：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   提示符会变成类似 `root@655461ab2cde:/ros_ws#` 的样子。有了 `--name makerspet`，之后就能在同一个容器中打开更多终端。

![容器正在运行；提示符以 root@ 开头。](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. 再打开两个终端。我把窗口拆分成窗格（在 Windows Terminal 中按 **Alt+Shift+-**）；用选项卡或单独的窗口也可以。
3. 在每个新终端中进入正在运行的容器：

    ```
    docker exec -it makerspet bash
    ```

![用 docker exec 在同一个容器中打开第二个窗格。](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    新窗格或选项卡打开的是普通 PowerShell（`PS C:\Users\...>`），ROS2 命令在这里不能用。先运行 `docker exec -it makerspet bash`，确认提示符以 `root@` 开头。我在视频里就犯了这个错。

![糟糕：这条 ros2 命令输进了 PowerShell。先运行 docker exec。](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### 在 Ubuntu 电脑上

改用配套文章中的这些命令（把 Terminator 拆分成三个终端）：

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

地图保存在 `~/maps` 中。

## 启动 Gazebo 仿真

1. 在第一个容器终端中启动仿真世界：

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. 等待 Gazebo 窗口出现；第一次启动要等一会儿。终端会打印 `Successfully spawned entity [makerspet_mini]`。

<div class="pair" markdown="1">
![Gazebo 正在启动。](yt:7RVY4gUWgz4@2:08)
![仿真客厅；机器人是靠近底部的红色小圆盘。](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    忽略 ALSA / `Could not open playback device` 错误：Docker 里没有声卡。

!!! tip "在 Gazebo 中移动视角"
    滚动鼠标滚轮缩放，拖动平移。那个大红球只是一个物体；机器人是顶上有黑色激光雷达的红色小圆盘。

## 手动驾驶机器人

1. 在第二个容器终端中启动键盘遥控：

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. 它会列出按键：

   - `w` / `x`：增大 / 减小线速度（前进）
   - `a` / `d`：增大 / 减小角速度（转向）
   - `s`：保持直行（停止转向）
   - `Space`：强制停止
   - `CAPS`：大步长
   - `Ctrl-C`：退出

![teleop_keyboard 与 Gazebo 并排；按键说明在右下方。](yt:7RVY4gUWgz4@2:38)

3. 在遥控终端中点一下，开始驾驶。每按一次键，速度变化一点。机器人保持这个速度，直到你改变它；按 **Space** 停止。

![驾驶机器人；每按一次键都会打印新的速度。](yt:7RVY4gUWgz4@3:02)

## 启动 SLAM 和 Nav2

让 Gazebo 和键盘遥控继续运行。

1. 在第三个容器终端中运行：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` 使用仿真器的时钟；`slam:=True` 构建新地图，而不是加载保存的地图。

![导航的 launch 命令。](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz 打开。使用 SLAM 时，Localization 显示 `inactive`，这是正常的。地图上白色是空闲地面，深色轮廓是墙壁和家具，灰绿色是未探索区域。

![带 Displays 和 Navigation 2 面板的 RViz。](yt:7RVY4gUWgz4@4:32)

!!! tip "摆放窗口"
    我用地图左边缘的小箭头隐藏 RViz 侧边面板，把 Gazebo 放左边、RViz 放右边、终端放下面。如果 RViz 太窄，**Nav2 Goal** 按钮会藏到工具栏的 `»` 后面；把窗口拉宽即可。

3. 用键盘遥控稍微开一开，看着地图扩大。

![用键盘遥控驾驶，同时 SLAM 构建地图。](yt:7RVY4gUWgz4@5:34)

4. 让机器人自己行驶之前，先按 **Ctrl-C** 停止键盘遥控，否则遥控和 Nav2 会争抢速度指令。

![用 Ctrl-C 停止键盘遥控。](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## 给机器人设定目标点

1. 点击 RViz 工具栏上的 **Nav2 Goal**。

![Nav2 Goal 按钮。](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. 在你想让机器人去的地方按住鼠标左键。
3. 朝它到达后应面对的方向拖动。绿色箭头表示目标点。
4. 松开鼠标。

![点击、按住并拖动；绿色箭头就是目标点。](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 规划出一条路径（粉色细线），机器人沿着它行驶。到达后，导航终端打印 `Reached the goal!` / `Goal succeeded`。

![Nav2 规划路径，机器人沿路径行驶。](yt:7RVY4gUWgz4@6:46)

6. 继续设定目标点，最好放在已探索（白色）区域的边缘，让激光雷达看到房间的新区域。

<div class="pair" markdown="1">
![一个远处的目标点，位于未探索的角落。](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 规划出绕开家具的路径。](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "如果机器人卡住了"
    如果 Navigation 2 面板中的 **Recoveries** 计数不断增加，就显示侧边面板，点击 **Cancel**，然后给一个更近的目标点。

![取消目标点。](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. 重复操作，直到墙壁围成一个闭合轮廓，里面没有灰绿色区域。

![完成的地图。](yt:7RVY4gUWgz4@9:24)

!!! note
    你也可以用 `teleop_keyboard` 手动给整个房间建图；两种方式 SLAM 都能用。

## 保存地图

1. 在一个空闲的容器终端中运行：

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![地图保存命令。](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. 等待出现 `Map saved successfully`。`map.pgm`（地图图像）和 `map.yaml`（尺寸、分辨率、原点）会保存到 `/root/maps`，也就是 Windows 上的 `C:\maps` 或 Ubuntu 上的 `~/maps`。

![地图已保存：/root/maps/map.pgm 和 map.yaml。](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. 用 XnView 打开 `map.pgm` 查看。

![在 XnView 中查看保存的地图。](frames/living_room_map_viewed_in_xnview.jpg)

## 全部关闭

1. 关闭 RViz。询问是否保存 `navigation.rviz` 时，点击 **Discard**，除非你本来就想改布局。

![关闭 RViz：点击 Discard。](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. 在导航和 Gazebo 终端中按 **Ctrl-C**，等它们退出。
3. 在每个容器终端中输入 `exit`。退出运行 `docker run` 的那个终端会停止容器，`--rm` 会删除它。你的地图安全地保存在电脑的 `C:\maps`（或 `~/maps`）中。

![用 exit 退出容器。](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
