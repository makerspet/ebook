# 6. 在模擬環境中練習（不需要機器人）

影片（英文）：[Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

搭配文章（英文）：[Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

安裝好電腦軟體之後，你隨時都可以做本章，甚至在套件寄到之前就能開始。一台模擬的 Maker's Pet Mini 機器人會在 Gazebo（一個 3D 機器人模擬器）裡的模擬客廳中行駛。它用模擬光達「看」東西，並執行和實體機器人相同的 ROS2 建圖（SLAM）和導航（Nav2）軟體。你會：

1. 啟動 Docker 容器和 Gazebo 模擬，
2. 用鍵盤駕駛機器人，
3. 啟動 SLAM 和 Nav2，在 RViz 中看著地圖逐漸建立，
4. 把機器人送到地圖上的目標點，直到房間探索完畢，
5. 把地圖存到你的電腦上。

軟體安裝好之後，大約需要 15 分鐘。影片是在 Windows 上錄製的；搭配文章中的 Ubuntu 指令也一併收錄在這裡。

!!! note "事前準備"
    - **Windows 電腦：**依照第 2 章安裝好的 WSL2、Docker Desktop、VcXsrv X 伺服器（XLaunch）、Windows PowerShell，以及 `kaiaai/kaiaai:iron` Docker 映像檔。
    - **Ubuntu 電腦：**依照第 8 章安裝好的 Docker Engine、Terminator 和 `kaiaai/kaiaai:iron` 映像檔。
    - 不論哪一種，都跳過 Arduino 和韌體的步驟。
    - 選用：[XnView](https://www.xnview.com/)（或任何能開啟 `.pgm` 的看圖軟體），用來查看儲存的地圖。

## 啟動 Docker、X 伺服器和 PowerShell（Windows）

1. 啟動 **Docker Desktop**，等它完成「Starting the Docker Engine…」。
2. 在 **Images** 分頁中，確認列出了標籤為 `iron` 的 `kaiaai/kaiaai`。如果沒有，請依照第 2 章把它 pull 下來。

![Docker Desktop 正在執行，並有 kaiaai/kaiaai:iron 映像檔。](yt:7RVY4gUWgz4@0:32)

3. 啟動 **XLaunch**。保留 **Multiple windows**，把 **Display number** 設為 `0`（不是預設的 `-1`），然後依照第 2 章完成精靈。Gazebo 和 RViz 的視窗會顯示在這個 X 伺服器上。

![在 XLaunch 中，把顯示編號設為 0。](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. 啟動 **Windows PowerShell**。

!!! tip
    下面的 `docker run` 指令會把 `C:\maps` 以 `/root/maps` 的名稱和容器共用，所以你在 Docker 中儲存的地圖會出現在電腦上。

## 啟動 Docker 容器

1. 在 PowerShell 中啟動容器（從搭配文章複製指令，以免打錯字）：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   提示字元會變成類似 `root@655461ab2cde:/ros_ws#` 的樣子。`--name makerspet` 讓你之後可以在同一個容器中開啟更多終端機。

![容器正在執行；提示字元以 root@ 開頭。](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. 再開兩個終端機。我把視窗分割成窗格（在 Windows Terminal 中按 **Alt+Shift+-**）；用分頁或視窗也可以。
3. 在每個新終端機中，進入執行中的容器：

    ```
    docker exec -it makerspet bash
    ```

![用 docker exec 在同一個容器中開啟第二個窗格。](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    新的窗格或分頁一開始是一般的 PowerShell（`PS C:\Users\...>`），ROS2 指令在那裡無法執行。請先執行 `docker exec -it makerspet bash`，並確認提示字元以 `root@` 開頭。我在影片中就犯了這個錯。

![糟糕：這個 ros2 指令是在 PowerShell 中輸入的。請先執行 docker exec。](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### 在 Ubuntu 電腦上

改用搭配文章中的這些指令（把 Terminator 分割成三個終端機）：

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

地圖會儲存到 `~/maps`。

## 啟動 Gazebo 模擬

1. 在第一個容器終端機中，啟動模擬世界：

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. 等待 Gazebo 視窗出現；第一次啟動需要一點時間。終端機會印出 `Successfully spawned entity [makerspet_mini]`。

<div class="pair" markdown="1">
![Gazebo 正在啟動。](yt:7RVY4gUWgz4@2:08)
![模擬的客廳；機器人是靠近下方的紅色小圓盤。](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    忽略 ALSA / `Could not open playback device` 錯誤：Docker 中沒有音效卡。

!!! tip "在 Gazebo 中移動視角"
    滾動滑鼠滾輪可以縮放，拖曳可以平移。那顆大紅球只是一個物體；機器人是頂上有黑色光達的紅色小圓盤。

## 手動駕駛機器人

1. 在第二個容器終端機中，啟動鍵盤遙控：

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. 它會列出按鍵：

   - `w` / `x`：增加 / 減少線速度（前進）
   - `a` / `d`：增加 / 減少角速度（轉向）
   - `s`：保持直行（停止轉向）
   - `Space`：強制停止
   - `CAPS`：大幅調整
   - `Ctrl-C`：離開

![teleop_keyboard 在 Gazebo 旁邊；按鍵說明在右下方。](yt:7RVY4gUWgz4@2:38)

3. 在遙控終端機中按一下，開始駕駛。每按一次鍵，速度就會改變一點。機器人會維持這個速度，直到你改變它；按 **Space** 停止。

![駕駛機器人；每按一次鍵就印出新的速度。](yt:7RVY4gUWgz4@3:02)

## 啟動 SLAM 和 Nav2

讓 Gazebo 和遙控繼續執行。

1. 在第三個容器終端機中，執行：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` 會使用模擬器的時鐘；`slam:=True` 會建立新地圖，而不是載入儲存的地圖。

![導航的 launch 指令。](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz 會開啟。使用 SLAM 時，Localization 顯示 `inactive`，這是正常的。在地圖上，白色是空地，深色輪廓是牆壁和家具，灰綠色是尚未探索的區域。

![RViz 和 Displays、Navigation 2 面板。](yt:7RVY4gUWgz4@4:32)

!!! tip "排列視窗"
    我用地圖左邊緣的小箭頭隱藏 RViz 的側邊面板，然後把 Gazebo 放左邊、RViz 放右邊、終端機放下面。如果 RViz 太窄，**Nav2 Goal** 按鈕會藏在工具列的 `»` 後面；把視窗拉寬就好。

3. 用遙控稍微四處開一下，看著地圖逐漸擴大。

![用遙控駕駛，SLAM 同時建立地圖。](yt:7RVY4gUWgz4@5:34)

4. 讓機器人自己行駛之前，先按 **Ctrl-C** 停止遙控，否則遙控和 Nav2 會互搶速度指令。

![用 Ctrl-C 停止遙控。](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## 把機器人送到目標點

1. 點選 RViz 工具列上的 **Nav2 Goal**。

![Nav2 Goal 按鈕。](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. 在你想讓機器人去的地方按住滑鼠左鍵。
3. 朝它抵達時要面向的方向拖曳。綠色箭頭代表目標點。
4. 放開滑鼠。

![按住並拖曳；綠色箭頭就是目標點。](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 會規劃一條路徑（粉紅色細線），機器人會沿著它走。抵達時，導航終端機會印出 `Reached the goal!` / `Goal succeeded`。

![Nav2 規劃路徑，機器人沿著它走。](yt:7RVY4gUWgz4@6:46)

6. 繼續設定目標點，最好設在已探索（白色）區域的邊緣，讓光達看到房間的新區域。

<div class="pair" markdown="1">
![一個遠距離的目標點，指向未探索的角落。](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 規劃出繞過家具的路徑。](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "如果機器人卡住了"
    如果 Navigation 2 面板中的 **Recoveries** 計數一直增加，請顯示側邊面板，點選 **Cancel**，再給一個比較近的目標點。

![取消目標點。](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. 重複這些步驟，直到牆壁形成封閉的輪廓，裡面不再有灰綠色的區域。

![完成的地圖。](yt:7RVY4gUWgz4@9:24)

!!! note
    你也可以用 `teleop_keyboard` 手動建立整個房間的地圖；兩種方式 SLAM 都能用。

## 儲存地圖

1. 在空閒的容器終端機中，執行：

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![地圖儲存指令。](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. 等待 `Map saved successfully` 出現。`map.pgm`（地圖影像）和 `map.yaml`（大小、解析度、原點）會存到 `/root/maps`，也就是 Windows 上的 `C:\maps` 或 Ubuntu 上的 `~/maps`。

![地圖已儲存：/root/maps/map.pgm 和 map.yaml。](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. 用 XnView 開啟 `map.pgm` 來查看。

![在 XnView 中查看儲存的地圖。](frames/living_room_map_viewed_in_xnview.jpg)

## 關閉所有程式

1. 關閉 RViz。詢問是否儲存 `navigation.rviz` 時，除非你本來就想改版面配置，否則請點選 **Discard**。

![關閉 RViz：點選 Discard。](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. 在導航和 Gazebo 終端機中按 **Ctrl-C**，等它們結束。
3. 在每個容器終端機中輸入 `exit`。離開執行 `docker run` 的那個終端機時，容器會停止，`--rm` 會把它刪除。你的地圖安全地存在電腦上的 `C:\maps`（或 `~/maps`）中。

![用 exit 離開容器。](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
