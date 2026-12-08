# 4. 遙控機器人，建立你家的地圖

影片（英文）：[Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

在本章中，你會用電腦鍵盤駕駛機器人在家裡繞一圈，同時讓 ROS2 根據光達的掃描資料建立地圖，最後把地圖存到電腦上。下一章，機器人就會用這張地圖自己行駛。

你需要一台已經組裝、燒錄並連線好的機器人（第 1–3 章），以及 Windows 電腦上的 Docker Desktop、VcXsrv 和 PowerShell。建立一兩個房間的地圖大約需要 15–30 分鐘。

![機器人用光達建立房間的地圖，再根據這張地圖自己行駛。](yt:7uo4BGxWHCA@0:05)

## 整理你的空間

光達只能看到雷射所在高度的一個薄薄的水平切面，所以有些東西它看不見。

!!! update "影片錄製後的更新"
    - 光達偵測不到的物體，要用東西擋起來，例如紙板：黑色（不反光）、透明、太低而碰不到雷射平面、非常細或稀疏（細網）、被近紅外光強烈照射（陽光、白熾燈泡）的物體，以及鏡子或高反光的物體。
    - 機器人無法開過厚地毯，也無法越過高於約 5 mm（1/5″）的門檻。
    - 建圖時保持場景不變，例如不要開關門。
    - 把雜物收好，障礙物之間留出足夠的空間。
    - 斜坡要擋起來。斜坡會讓雷射平面傾斜，把地圖弄壞。

## 啟動機器人軟體

1. 確認 Docker Desktop 正在執行。

2. 啟動 X 伺服器，RViz 需要它才能開啟視窗：執行 XLaunch，保留 **Multiple windows**，把 **Display number** 設為 `0`，接下來一路按 **Next**，最後按 **Finish**。它的圖示會出現在系統匣中。

    ![在 XLaunch 中，把 Display number 設為零。](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. 開啟 Windows PowerShell。
4. 在 PowerShell 視窗中按一下，再按 **Alt+Shift+-** 把它水平分割。重複這個動作，直到有上、中、下三個窗格。

5. 在**上方**視窗中，啟動機器人軟體：

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    和第 3 章相比，這裡多了 `-v c:\maps:/root/maps`，它把 Windows 上的 `C:\maps` 和容器中的 `/root/maps`（`~/maps`）共用。如果沒有這個參數，容器結束時 `--rm` 會把你的地圖刪掉。

    ![啟動 Docker 映像檔，並共用 maps 資料夾。](yt:7uo4BGxWHCA@1:23)

6. 在**中間**和**下方**視窗中，開啟同一個容器的 shell：

    ```
    docker exec -it makerspet bash
    ```

    每個視窗都會顯示 `root@...:/ros_ws#` 提示字元。

    ![用 docker exec 再開兩個 shell。](yt:7uo4BGxWHCA@1:30)

7. 點選啟動訊息中的 `https://github.com/kaiaai/kaiaai`，捲動到 **Command cheat sheets** › **Operate a physical robot**，就能複製、貼上指令。

    ![實體機器人的指令速查表。](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## 機器人上電

1. 在**上方**視窗中，啟動 ROS2 和機器人要連線的 micro-ROS agent：

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![在上方視窗中啟動 ROS2 和 micro-ROS。](yt:7uo4BGxWHCA@1:52)

2. 打開機器人的電源，把它放在地板上。

    <div class="pair" markdown="1">
    ![打開電源開關。](yt:7uo4BGxWHCA@1:58)
    ![把機器人放在地板上。](yt:7uo4BGxWHCA@2:02)
    </div>

3. 機器人連上之後，上方視窗會印出它的訊息，包括光達型號。

    ![機器人已經連上。](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    透過 WiFi 連線時，偶爾出現 `message(s) lost` 和 `RESULT_CRC_ERROR` 是正常的。想讓它們少出現，請給機器人強的 WiFi 訊號，並在機器人執行時讓網路保持清閒：例如，不要在同一個 WiFi 上的其他電腦或手機串流影片。

## 開始遙控和建圖

1. 在**下方**視窗中，啟動鍵盤遙控：

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![在下方視窗中啟動遙控。](yt:7uo4BGxWHCA@2:15)

2. 在**中間**視窗中，啟動帶有 SLAM（同步定位與建圖）的 Nav2 和 RViz：

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![在中間視窗中啟動建圖。](yt:7uo4BGxWHCA@2:27)

3. 幾秒後 RViz 會開啟，可以看到地圖開始成形。

    ![地圖開始在機器人周圍成形。](yt:7uo4BGxWHCA@2:38)

!!! note
    指令參考中，「Create a map while driving manually」底下也列出了 `ros2 launch kaiaai_bringup cartographer.launch.py`。影片中用的是 `navigation.launch.py slam:=True`。

## 四處行駛，建立你家的地圖

1. 在**下方**視窗中按一下，讓它接收你的按鍵。
2. 駕駛機器人：

    | 按鍵 | 動作 |
    |---|---|
    | `w` / `x` | 增加 / 減少線速度（前進） |
    | `a` / `d` | 增加 / 減少角速度（轉向） |
    | `s` | 保持直行 |
    | `CAPS` | 大幅調整 |
    | `Space` | 強制停止 |
    | `CTRL-C` | 離開 |

    按鍵會一段一段地改變速度；機器人會持續移動，直到你改變速度或按下 `Space`。

    ![遙控按鍵。](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. 盡量開慢一點。影片中用的是 0.05 m/s 和 0.2 rad/s，也就是從靜止狀態按一兩下按鍵。

    ![慢慢開，地圖會更好。](yt:7uo4BGxWHCA@2:53)

4. 走遍每個房間，沿著牆壁、繞著家具行駛，直到地圖沒有缺口。

    ![機器人探索時，地圖逐漸擴大（16 倍速）。](yt:7uo4BGxWHCA@3:10)

!!! update "影片錄製後的更新"
    **地圖歪斜或變形？**慢慢開、慢慢轉；動作太快會讓 SLAM 嚴重歪斜。用 `ros2 launch kaiaai_bringup monitor_robot.launch.py` 檢查感測器，並先從簡單的房間開始（中間只有一個障礙物）。

    **地圖變形，或機器人漂離地圖？**車輪的實際速度可能和指令不符，通常是 `config.yaml` 中的編碼器 PPR（每轉脈衝數）設錯了。用 `ros2 param get /pet motor.encoder.ppr` 讀取它。要測量 PPR，請計算車輪轉一圈的編碼器計數，再除以 4（韌體會把 PPR 乘以 4，以計算正交訊號的邊緣）。設定正確的 PPR 和馬達能達到的 Max RPM，然後重新上傳 sketch 資料。

    **直線行駛時掃描結果往旁邊滑？**如果轉向看起來正確，里程計也校正過了，那就是光達安裝時相對於它的 URDF 座標系轉了一個角度。把偏航角（yaw）的偏移量加到雷射關節的 rpy 上；如果光達轉了 180° 安裝，就加上 3.14 rad。

## 儲存地圖並關機

1. 在**下方**視窗中按一下，再按 **Ctrl+C** 停止遙控。

2. 在同一個視窗中，儲存地圖：

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    這會把 `map.pgm`（影像）和 `map.yaml`（解析度和原點）寫到 `C:\maps`。等待 `Map saved successfully` 出現。

    ![儲存地圖。](yt:7uo4BGxWHCA@4:23.5)

    ![地圖儲存成功。](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. 在中間和上方視窗中按 **Ctrl+C**，等待程序結束。

    ![用 Ctrl+C 結束所有工作。](yt:7uo4BGxWHCA@4:30)

4. 在每個 shell 中輸入 `exit`，然後關閉 PowerShell。
5. 關閉機器人的電源。

!!! update "影片錄製後的更新"
    `--rm` 會捨棄你在容器內所做的變更（你的地圖安全地存在 `C:\maps`）。如果要保留其他變更，例如編輯過的設定檔，請在離開容器*之前*，從另一個 PowerShell 視窗把執行中容器的變更存成映像檔（commit 容器）：

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    不要 commit 或發布含有機密資訊（例如你的 WiFi 帳號密碼）的映像檔。

## 查看你的地圖

1. 開啟檔案總管，在網址列輸入 `C:\maps`。

    ![在檔案總管中前往 C:\maps。](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm 和 map.yaml。](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. 用能開啟 PGM 的看圖軟體開啟 `map.pgm`：可以用影片中的 GIMP for Windows（https://www.gimp.org/downloads/），或較輕量的 XnView。白色是空地，黑色是障礙物，灰色是尚未探索的區域。

    ![在 GIMP 中開啟的地圖。](yt:7uo4BGxWHCA@5:12)

3. 如果地圖看起來是轉過的，在 GIMP 中使用 **View › Flip & Rotate › Rotate 90° counter-clockwise**（或其他合適的選項）。這只會旋轉顯示畫面，不會改變檔案。

    ![在 GIMP 中旋轉顯示畫面。](yt:7uo4BGxWHCA@5:18)

!!! tip
    不要編輯 `map.pgm` 再重新存檔。下一章機器人會搭配 `map.yaml` 使用它。

乾淨的地圖有筆直的牆壁、封閉的輪廓，以及很少的零星雜點。如果你的地圖亂得多，請把雜物收好、開慢一點，再建一次圖。

![乾淨的地圖。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

下一步：讓機器人用這張地圖自己行駛。
