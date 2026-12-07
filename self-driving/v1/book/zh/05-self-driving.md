# 5. 让机器人自主探索和导航

视频（英文）：[Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

现在机器人要自己开了。它先探索你家并构建地图。然后你保存地图，在 RViz 中点击任意位置；机器人会规划路径、开过去，并绕开障碍物。

你的机器人应当已经组装好、完成上电调试，并连上了 WiFi 和你的电脑。第 4 章会有帮助：它用的是同样的 Docker 镜像、终端和 RViz。留出大约 30 分钟，大部分时间是看机器人探索。

![机器人自主开到椅子底下；RViz 显示地图和规划出的路径。](yt:RCPUQmvS37Q@0:14)

## 布置你的场地

激光雷达只能看到传感器高度上一个水平面内的障碍物；更低的东西它都看不见。机器人还会卡在厚地毯和高门槛上。

1. 移走低矮的物体，或用纸板把它们挡起来，让激光雷达能看到。
2. 移走厚地毯和高门槛，或把它们挡起来。

![用纸板挡住低矮的障碍物，或把它们移走。](yt:81-9q7QfkHs@0:44)

![移走厚地毯。](yt:81-9q7QfkHs@0:46)

!!! update "视频录制后的更新"
    还要做好以下准备：

    - 把激光雷达检测不到的物体挡起来（例如用纸板）：黑色（不反光）的、透明的、太低够不到激光平面的、太小的（例如稀疏的细网）、镜子和高反光物体，以及被强近红外光照射的物体（阳光、白炽灯）。
    - 机器人开不过厚地毯，也开不过高于约 5 mm（1/5″）的门槛。
    - 建图时保持场景静止；例如，不要开关门。
    - 清理杂物，在障碍物之间留出足够空间。
    - 把斜坡挡起来：斜坡会让激光雷达的激光平面倾斜，把地图搞乱。

## 启动机器人软件

你要用三个命令窗口：一个运行 Docker 容器和机器人连接，一个运行建图和导航，一个运行探索和保存地图。

1. 打开 Windows PowerShell，在窗口中点一下，按 **Alt+Shift+-** 把它水平拆分。重复操作，直到有上、中、下三个窗格。

2. 在上方窗口中启动 Docker 镜像：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` 把电脑上的 `c:\maps` 与容器共享，这样容器停止后，你保存的地图仍然保留。

![在上方窗口中启动 Docker 镜像。](yt:81-9q7QfkHs@1:16)

!!! tip
    先启动 X 服务器：从桌面启动 **XLaunch**，显示编号设为 `0`（第 2 章）。没有它，RViz 打不开窗口。

!!! update "视频录制后的更新"
    除了 `kaiaai/kaiaai:iron`，还有一个 ROS 2 Jazzy 镜像 `kaiaai/kaiaai:jazzy`。要使用它，改掉命令末尾的标签即可。

3. 按住 Ctrl 点击容器打印出的帮助链接 `https://github.com/kaiaai/kaiaai`。本章的每条命令都在那里的 **Command cheat sheets** 下，可以直接复制粘贴。

![按住 Ctrl 点击帮助链接，打开命令参考。](yt:81-9q7QfkHs@1:24)

4. 在另外两个窗口中，各打开一个容器内的 Bash shell：

    ```
    docker exec -it makerspet bash
    ```

![在中间和下方窗口中打开 Bash shell。](yt:81-9q7QfkHs@1:30)

## 连接机器人

1. 在上方窗口中启动与机器人的通信：

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![在上方窗口中启动机器人通信。](yt:81-9q7QfkHs@1:48)

2. 打开机器人电源，把它放到地上。它连上 WiFi 和你的电脑后，上方窗口会打印它的消息。

![机器人已连接：上方窗口显示它的消息。](yt:81-9q7QfkHs@2:02)

## 让机器人探索并建图

1. 在中间窗口中启动建图、导航和可视化。`slam:=True` 会在导航的同时构建新地图（SLAM：同步定位与建图）：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![在中间窗口中启动建图和导航。](yt:81-9q7QfkHs@2:14)

2. RViz 打开，显示刚开始的地图，左侧是 **Navigation 2** 面板。

![RViz 显示刚开始的地图和 Navigation 2 面板。](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. 在下方窗口中启动探索：

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![在下方窗口中启动探索。](yt:81-9q7QfkHs@2:34)

4. 看着机器人探索。软件会不断把它派往*前沿*，也就是已建图区域与未知区域的交界，直到没有地方可探索为止。

![机器人探索时地图逐渐扩大。](yt:81-9q7QfkHs@2:52)

5. 没有前沿剩下时，机器人回到起点，下方窗口报告 `All frontiers traversed/tried out, stopping.`

![探索结束：地图已完成。](yt:81-9q7QfkHs@2:56)

## 保存地图

1. 在下方窗口中按 Ctrl-C 停止探索。

2. 在同一个窗口中保存地图：

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. 等待出现 `Map saved successfully`。地图是两个文件：`/root/maps/map.pgm`（图像）和 `/root/maps/map.yaml`（它的设置），它们同时也在你电脑的 `c:\maps` 中。

![地图保存工具报告成功。](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## 把机器人派往目的地

导航仍在使用你的新地图运行，所以你马上就可以派机器人去各处。

1. 点击 RViz 工具栏中的 **Nav2 Goal**。

![点击 Nav2 Goal。](yt:81-9q7QfkHs@3:24)

2. 在地图上你想让机器人去的地方按住鼠标。
3. 拖动鼠标，设定它到达后应该朝向的方向（绿色箭头）。
4. 松开鼠标，看机器人自己开过去。

<div class="pair" markdown="1">
![在目的地上按住鼠标。](yt:81-9q7QfkHs@3:26)
![拖动设定朝向，然后松开。](yt:81-9q7QfkHs@3:28)
</div>

![机器人沿着规划出的路径（细线）开往目标点。](yt:81-9q7QfkHs@3:30)

5. 再试几个目的地。

## 使用保存的地图自主导航

下次可以跳过探索，直接加载保存的地图。

1. 在中间窗口中按 Ctrl-C 停止建图和导航。

2. 在中间窗口中，用保存的地图启动导航：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![用保存的地图启动导航。](yt:81-9q7QfkHs@4:06)

3. RViz 显示保存的地图。机器人还不知道自己在哪里，所以 **Navigation 2** 面板显示 `unknown`。

4. 点击工具栏中的 **2D Pose Estimate**。

![点击 2D Pose Estimate。](yt:81-9q7QfkHs@4:20)

5. 在地图上机器人*当前*所在的位置按住鼠标，朝它面对的方向拖动，然后松开。

![在机器人所在位置点击，拖动以匹配它的朝向。](yt:81-9q7QfkHs@4:28)

6. 出现一团绿色箭头：这是机器人对自身位置的猜测。机器人行驶时会把激光雷达读数与地图匹配，这团箭头随之收拢。机器人准备就绪。

![绿色粒子云显示估计的位置。](yt:81-9q7QfkHs@4:32)

7. 像之前一样，用 **Nav2 Goal** 设定目的地。

8. **Navigation 2** 面板显示导航和定位是否为 `active`，以及预计到达时间、剩余距离、已用时间和恢复次数。

![Navigation 2 面板显示导航状态。](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## 关闭

1. 在每个窗口中按 Ctrl-C。

2. 在上方窗口中输入 `exit` 停止 Docker 容器。它是用 `--rm` 启动的，所以会被删除；你的地图安全地保存在 `c:\maps` 中。

3. 关闭 PowerShell。

## 如果导航失败：“Goal Failed”错误

**Goal Failed** 表示机器人找不到通往目标点的安全路径。通常是障碍物靠得太近。机器人需要身边有足够的空间：如果路径离障碍物太近，即使不会碰到，机器人也会拒绝出发。

解决办法：

- 建一张干净的地图。如果地图歪斜或杂乱，就慢慢开，重新建图。
- 移走障碍物。
- 在剩下的障碍物之间留出足够空间。

![一张漂亮、干净的地图。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    电脑太慢也会导致导航失败。留意 `Transform data too old when converting from odom to map` 这类错误：说明处理里程计花的时间太长。关掉其他占资源的程序，或换一台更快的电脑。

## 调整导航参数

要调整建图和导航，编辑 `navigation.yaml`。它在容器中的位置是：

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

调参需要反复试验；搜索“ROS2 Nav2 tuning”可以找到教程。你最可能改的设置：

- **速度。**自主行驶的速度由 Nav2 控制器决定，而不是键盘遥控。在 `controller_server` 的 `FollowPath` 下：
  - `max_vel_x`：最大前进速度，单位 m/s（默认 0.22）。逐步调高，例如调到 0.30，并把 `max_speed_xy` 设为相同的值。
  - `max_vel_theta`：最大转向速度，单位 rad/s（默认 1.0）。
  - `acc_lim_x` 和 `acc_lim_theta`：可选，让机器人更快达到目标速度。
- **膨胀半径（inflation radius）。**机器人与障碍物保持的距离。越大越安全，但在狭窄空间里会出现更多“Goal Failed”错误。

!!! warning
    让 `max_vel_x` 远低于 0.4 m/s，这是传动系统的机械极限（200 RPM 电机，降额到 90%）。速度越高，规划器的反应时间也越少，所以要小步调高数值，每改一次都测试一下。

重启导航的 launch（Ctrl-C，然后重新启动）使改动生效。用 `--rm` 启动的容器停止后会丢失你的修改；要保留它们，请在退出前从 Windows 命令窗口把容器提交到你的镜像：

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    找到了比 `navigation.yaml` 默认值更好的参数？欢迎在 Maker's Pet 支持论坛上分享。

!!! note "运行多台机器人"
    每台机器人启动一个 Docker 容器，每个容器使用不同的 `--name` 和主机 UDP 端口，并让每台机器人的 WiFi 配置指向自己的端口。例如（其他选项同上）：

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    然后用 `docker exec -it makerspet1 bash` 或 `docker exec -it makerspet2 bash` 打开 shell。
