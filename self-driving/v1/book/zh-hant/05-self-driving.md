# 5. 讓機器人自主探索與導航

影片（英文）：[Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

現在你的機器人要自己行駛了。它會先探索你家並建立地圖。接著你儲存地圖，在 RViz 中點選任何位置；機器人會規劃路徑、開到那裡，並繞過沿途的障礙物。

你的機器人應該已經組裝好、完成上電測試，並連上 WiFi 和你的電腦。第 4 章會有幫助：它用的是同樣的 Docker 映像檔、終端機和 RViz。預留大約 30 分鐘，大部分時間是看著機器人探索。

![機器人自己開到椅子底下；RViz 顯示地圖和規劃好的路徑。](yt:RCPUQmvS37Q@0:14)

## 整理你的空間

光達只能在感測器高度的一個水平面上看到障礙物；比它低的東西都看不見。機器人也會卡在厚地毯和高門檻上。

1. 移開低矮的物體，或用紙板擋起來，讓光達看得到。
2. 移開或擋住厚地毯和高門檻。

![用紙板擋住低矮的障礙物，或把它們移開。](yt:81-9q7QfkHs@0:44)

![移開厚地毯。](yt:81-9q7QfkHs@0:46)

!!! update "影片錄製後的更新"
    另外也要做好以下準備：

    - 光達偵測不到的物體，要擋起來（例如用紙板）：黑色（不反光）、透明、太低而碰不到雷射平面、太小（例如稀疏的細網）的物體、鏡子和高反光的物體，以及被強烈近紅外光照射（陽光、白熾燈泡）的物體。
    - 機器人無法開過厚地毯，也無法越過高於約 5 mm（1/5″）的門檻。
    - 建圖時保持場景不變，例如不要開關門。
    - 把雜物收好，障礙物之間留出足夠的空間。
    - 斜坡要擋起來：斜坡會讓光達的雷射平面傾斜，把地圖弄亂。

## 啟動機器人軟體

你會用到三個指令視窗：一個給 Docker 容器和機器人連線，一個給建圖和導航，一個給探索和儲存地圖。

1. 開啟 Windows PowerShell，在視窗中按一下，再按 **Alt+Shift+-** 把它水平分割。重複這個動作，直到有上、中、下三個窗格。

2. 在上方視窗中，啟動 Docker 映像檔：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` 會把電腦上的 `c:\maps` 和容器共用，所以容器停止後，你儲存的地圖還在。

![在上方視窗中啟動 Docker 映像檔。](yt:81-9q7QfkHs@1:16)

!!! tip
    先啟動 X 伺服器：從桌面執行 **XLaunch**，顯示編號設為 `0`（第 2 章）。沒有它，RViz 就無法開啟視窗。

!!! update "影片錄製後的更新"
    除了 `kaiaai/kaiaai:iron`，另外也有 ROS 2 Jazzy 映像檔 `kaiaai/kaiaai:jazzy`。要使用它，請修改指令最後的標籤。

3. 按住 Ctrl 點選容器印出的說明連結 `https://github.com/kaiaai/kaiaai`。本章的每個指令都在那裡的 **Command cheat sheets** 底下，可以直接複製、貼上。

![按住 Ctrl 點選說明連結，開啟指令參考。](yt:81-9q7QfkHs@1:24)

4. 在另外兩個視窗中，各自開啟容器內的 Bash shell：

    ```
    docker exec -it makerspet bash
    ```

![在中間和下方視窗中開啟 Bash shell。](yt:81-9q7QfkHs@1:30)

## 連線到你的機器人

1. 在上方視窗中，啟動和機器人的通訊：

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![在上方視窗中啟動機器人通訊。](yt:81-9q7QfkHs@1:48)

2. 打開機器人的電源，把它放在地板上。它連上 WiFi 和你的電腦後，上方視窗會印出它的訊息。

![機器人已連線：上方視窗顯示它的訊息。](yt:81-9q7QfkHs@2:02)

## 讓機器人探索並建立地圖

1. 在中間視窗中，啟動建圖、導航和視覺化。`slam:=True` 會在導航的同時建立新地圖（SLAM：同步定位與建圖）：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![在中間視窗中啟動建圖和導航。](yt:81-9q7QfkHs@2:14)

2. RViz 開啟後會顯示剛開始的地圖，左側是 **Navigation 2** 面板。

![RViz 顯示剛開始的地圖和 Navigation 2 面板。](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. 在下方視窗中，啟動探索：

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![在下方視窗中啟動探索。](yt:81-9q7QfkHs@2:34)

4. 看著你的機器人探索。軟體會不斷把它送往*邊界*，也就是已建圖區域和未知區域的交界，直到沒有地方可以探索為止。

![機器人探索時，地圖逐漸擴大。](yt:81-9q7QfkHs@2:52)

5. 沒有邊界可探索時，機器人會回到起點，下方視窗會顯示 `All frontiers traversed/tried out, stopping.`

![探索結束：地圖完成了。](yt:81-9q7QfkHs@2:56)

## 儲存地圖

1. 在下方視窗中按 Ctrl-C 停止探索。

2. 在同一個視窗中，儲存地圖：

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. 找到 `Map saved successfully`。地圖由兩個檔案組成：`/root/maps/map.pgm`（影像）和 `/root/maps/map.yaml`（它的設定），在電腦的 `c:\maps` 中也看得到。

![地圖儲存程式回報成功。](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## 把機器人送到目的地

導航仍在用你的新地圖執行，所以你可以馬上把機器人送到各個地方。

1. 點選 RViz 工具列上的 **Nav2 Goal**。

![點選 Nav2 Goal。](yt:81-9q7QfkHs@3:24)

2. 在地圖上你想讓機器人去的地方按住滑鼠。
3. 拖曳以設定它抵達時要面向的方向（綠色箭頭）。
4. 放開滑鼠，看著你的機器人自己行駛。

<div class="pair" markdown="1">
![在目的地按住滑鼠。](yt:81-9q7QfkHs@3:26)
![拖曳以設定方向，然後放開。](yt:81-9q7QfkHs@3:28)
</div>

![機器人沿著規劃好的路徑（細線）開到目標點。](yt:81-9q7QfkHs@3:30)

5. 再多試幾個目的地。

## 用儲存的地圖自主導航

下次可以跳過探索，直接載入儲存的地圖。

1. 在中間視窗中按 Ctrl-C，停止建圖和導航。

2. 在中間視窗中，用你儲存的地圖啟動導航：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![用儲存的地圖啟動導航。](yt:81-9q7QfkHs@4:06)

3. RViz 會顯示儲存的地圖。機器人還不知道自己在哪裡，所以 **Navigation 2** 面板顯示 `unknown`。

4. 點選工具列上的 **2D Pose Estimate**。

![點選 2D Pose Estimate。](yt:81-9q7QfkHs@4:20)

5. 在地圖上機器人*目前*的位置按住滑鼠，朝它面向的方向拖曳，然後放開。

![在機器人的位置按一下，拖曳到和它的方向一致。](yt:81-9q7QfkHs@4:28)

6. 畫面上會出現一團綠色箭頭：這是機器人對自己位置的猜測。機器人行駛時會把光達讀數和地圖比對，這團箭頭就會逐漸收攏。機器人已經準備好了。

![綠色粒子雲顯示估計的位置。](yt:81-9q7QfkHs@4:32)

7. 和之前一樣，用 **Nav2 Goal** 設定目的地。

8. **Navigation 2** 面板會顯示導航和定位是否為 `active`，以及預計抵達時間、剩餘距離、已花費時間和恢復次數。

![Navigation 2 面板顯示導航狀態。](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## 關機

1. 在每個視窗中按 Ctrl-C。

2. 在上方視窗中輸入 `exit`，停止 Docker 容器。它是用 `--rm` 啟動的，所以會被刪除；你的地圖安全地存在 `c:\maps`。

3. 關閉 PowerShell。

## 導航失敗時：「Goal Failed」錯誤

**Goal Failed** 表示機器人找不到通往目標點的安全路徑。通常是障礙物靠得太近。機器人需要周圍有足夠的空間：如果路徑離障礙物太近，就算不會碰到，機器人也會拒絕行駛。

解決方法：

- 建立一張乾淨的地圖。如果地圖歪斜或雜亂，請慢慢開，重新建圖。
- 移開障礙物。
- 在剩下的障礙物之間留出足夠的空間。

![一張漂亮、乾淨的地圖。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    電腦太慢也會讓導航失敗。注意像 `Transform data too old when converting from odom to map` 這樣的錯誤：表示處理里程計花了太久。請關閉其他耗資源的程式，或改用更快的電腦。

## 調整導航

要調整建圖和導航，請編輯 `navigation.yaml`。它在容器內的這個位置：

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

調整需要反覆實驗；可以搜尋「ROS2 Nav2 tuning」找教學。你最可能修改的設定：

- **速度。**自主行駛的速度由 Nav2 控制器決定，不是遙控程式。在 `controller_server` 的 `FollowPath` 底下：
  - `max_vel_x`：最高前進速度，單位 m/s（預設 0.22）。逐步調高，例如調到 0.30，並把 `max_speed_xy` 設成相同的值。
  - `max_vel_theta`：最高轉向速度，單位 rad/s（預設 1.0）。
  - `acc_lim_x` 和 `acc_lim_theta`：可選擇調整，讓機器人更快達到目標速度。
- **膨脹半徑。**機器人和障礙物保持的距離。越大越安全，但在狹窄空間中會出現更多「Goal Failed」錯誤。

!!! warning
    讓 `max_vel_x` 保持在 0.4 m/s 以下，並留足餘裕；這是傳動系統的機械極限（200 RPM 馬達，降額 90%）。速度越快，路徑規劃器的反應時間也越少，所以請小幅調高數值，每次修改都要測試。

重新啟動導航的 launch（按 Ctrl-C，再啟動一次）來套用變更。用 `--rm` 啟動的容器停止時會遺失你的修改；要保留它們，請在離開之前，從 Windows 指令視窗把容器的變更存成映像檔（commit 容器）：

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    找到比 `navigation.yaml` 預設值更好的數值了嗎？請分享到 Maker's Pet 支援論壇。

!!! note "執行多台機器人"
    每台機器人啟動一個 Docker 容器，各自使用不同的 `--name` 和主機 UDP 連接埠，並把每台機器人的 WiFi 設定指向它的連接埠。例如（其他選項同上）：

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    然後用 `docker exec -it makerspet1 bash` 或 `docker exec -it makerspet2 bash` 開啟 shell。
