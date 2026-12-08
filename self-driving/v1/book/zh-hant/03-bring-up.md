# 3. 上傳韌體，完成機器人上電測試

影片（英文）：[Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

你要把韌體和它的設定（「sketch 資料」）上傳到 ESP32，讓機器人連上你的 WiFi，並在電腦上啟動 ROS2 軟體。最後，你會用鍵盤讓車輪轉動，並看到即時的光達（LiDAR）資料。

你需要組裝好的機器人（第 1 章）和第 2 章安裝的電腦軟體。大約需要 30 分鐘。

## 上傳韌體

以下步驟使用 Arduino IDE 2.x。如果你用 IDE 1.8.19，請見下方的[如果你使用 Arduino IDE 1.8.19](#ide1-upload)；只有選單不同。

1. 開啟 `kaiaai-esp32` sketch。如果 IDE 提示更新程式庫或開發板，按一下 **LATER**。

   ![關閉更新提示視窗。不要更新。](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. 在電路板的電源開關**關閉**的狀態下，用 USB 把 ESP32 接到電腦。

   ![把 USB 傳輸線插上 ESP32。](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. 在開發板選單中選擇 **DOIT ESP32 DEVKIT V1** 和你的 COM 埠（影片中是 `COM3`）。

   ![選擇開發板和 COM 埠。](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. 按一下 **Upload**（向右箭頭）。第一次編譯需要一些時間。
5. 當輸出顯示 `Connecting....` 時，按住 **BOOT** 鍵 3 到 5 秒，讓 ESP32 進入下載模式。

   <div class="pair" markdown="1">
   ![上傳開始連線…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…現在按住 BOOT 3–5 秒。](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "影片錄製後的更新"
    有些 ESP32 開發板不需要按 BOOT；如果不按也能上傳成功，那就沒問題。如果失敗並顯示 `Failed to connect to ESP32: No serial data received`，請再試一次，並在 `Connecting...` 一出現時就按下 BOOT。

6. 確認上傳成功：輸出最後是 `Hash of data verified.` 和 `Hard resetting via RTS pin...`。

   ![韌體上傳成功。](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. 開啟 **Tools → Serial Monitor**（序列埠監控視窗），設為 **115200 baud**，然後按下 ESP32 的 **EN**（重置）鍵。

   ![按下 ESP32 的重置（EN）鍵。](frames/press_esp32_reset.jpg)

8. ESP32 開機後要求 sketch 資料，這是正常的：

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 要求 sketch 資料。](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## 上傳 sketch 資料

sketch 資料是機器人的設定檔 `config.yaml`，加上 WiFi 設定網頁。它存放在獨立的快閃記憶體區域（SPIFFS），所以要另外上傳。

1. **關閉 Serial Monitor**；它會占用 COM 埠，導致上傳失敗。
2. 開啟 **Sketch → Show Sketch Folder**，進入 `data` 資料夾。裡面有韌體開機時載入的 `config.yaml`、其他硬體的設定檔、`favicon.png` 和 `index.html`。

   ![data 資料夾。](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. 刪除所有 `.yaml` 檔，**只保留** `config_mini_bdc_30p.yaml`，也就是搭配 BDC-30P 電路板的 BLD-120MM-PACK 設定檔。保留 `favicon.png` 和 `index.html`。
4. 把 `config_mini_bdc_30p.yaml` 改名為 `config.yaml`。它設定 ESP32 的腳位、馬達和光達型號。

   <div class="pair" markdown="1">
   ![只保留 BDC-30P 的設定檔…](yt:tKfVU1n5TjA@1:44)
   ![…並把它改名為 config.yaml。](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. 在程式碼視窗內按一下，按 **Ctrl+Shift+P**，輸入 `Upload`，再按一下 **Upload SPIFFS to Pico/ESP8266/ESP32**。出現 `Connecting....` 時，按住 **BOOT** 3 到 5 秒。

   ![選擇 Upload SPIFFS to Pico/ESP8266/ESP32。](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   確認上傳成功：IDE 顯示 **SPIFFS upload completed!**

   ![sketch 資料上傳完成。](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. 如果一開始就失敗並顯示 `ERROR: No port specified, check IDE menus.`，請重新啟動 IDE 再試一次。這種情況很常見。

   ![常見的 SPIFFS 上傳錯誤。](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "如果 sketch 資料還是上傳失敗"
    - `Could not open COM3, the port doesn't exist`：關閉 Serial Monitor，檢查 USB 傳輸線，再試一次。
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`：`data` 裡有檔名超過 30 個字元。
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`：IDE 中選錯了開發板。

    更多內容請見附錄 B。

7. 關閉 SPIFFS Upload 輸出分頁，重新開啟 Serial Monitor，按下 **EN**。ESP32 會載入 `config.yaml` 並進入 WiFi 設定模式：

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![設定已載入；可以進行 WiFi 設定了。](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## 如果你使用 Arduino IDE 1.8.19 {: #ide1-upload }

如果你用的是 IDE 2.x，請跳過這一節。如果用的是 IDE 1.8.19，請改用以下步驟，取代上面兩節。

### 上傳韌體

1. 開啟 `kaiaai-esp32` sketch。如果 IDE 提示更新程式庫或開發板，請拒絕。
2. 在電路板的電源開關**關閉**的狀態下，用 USB 把 ESP32 接到電腦。

   ![把 USB 傳輸線插上 ESP32。](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. 選擇 **Tools → Board → ESP32 Arduino → ESP32 Dev Module**。

   ![選擇 ESP32 Dev Module。](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. 在 **Tools → Port** 下選擇你的 COM 埠。
5. 按一下 **Upload**（向右箭頭）。第一次編譯需要一些時間。
6. 當輸出顯示 `Connecting....` 時，按住 **BOOT** 3 到 5 秒。

   ![現在按住 BOOT 3–5 秒。](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "影片錄製後的更新"
    有些 ESP32 開發板不需要按 BOOT；如果不按也能上傳成功，那就沒問題。如果失敗並顯示 `Failed to connect to ESP32: No serial data received`，請再試一次，並在 `Connecting...` 一出現時就按下 BOOT。

7. 等上傳完成，確認上傳成功：輸出最後是 `Hash of data verified.` 和 `Hard resetting via RTS pin...`。

   ![在 IDE 1.8.19 中上傳韌體。](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. 開啟 **Tools → Serial Monitor**，把鮑率設為 **115200**。
9. 按下 ESP32 的 **EN**（重置）鍵。

   ![按下 ESP32 的重置（EN）鍵。](frames/press_esp32_reset.jpg)

10. 確認 ESP32 以新的韌體開機，並要求 sketch 資料：

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 以新的韌體開機。](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### 上傳 sketch 資料

1. **關閉 Serial Monitor。**它開著時會占用 COM 埠，導致 sketch 資料上傳失敗。
2. 開啟 **Sketch → Show Sketch Folder**，進入 `data` 資料夾。
3. 刪除所有 `.yaml` 檔，**只保留** `config_mini_bdc_30p.yaml`。保留 `favicon.png` 和 `index.html`。
4. 把 `config_mini_bdc_30p.yaml` 改名為 `config.yaml`。

   ![把它改名為 config.yaml。](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. 執行 **Tools → ESP32 Sketch Data Upload**。

   ![Tools → ESP32 Sketch Data Upload。](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. 當輸出顯示 `Connecting....` 時，按住 **BOOT** 3 到 5 秒。

   <div class="pair" markdown="1">
   ![輸出顯示 Connecting…](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…現在按住 BOOT 3–5 秒。](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. 確認上傳成功：狀態列顯示 **SPIFFS Image Uploaded**，輸出最後是 `Hash of data verified.` 和 `Hard resetting via RTS pin...`。

   ![sketch 資料上傳成功。](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "如果 sketch 資料上傳失敗"
    - `Could not open COM3, the port doesn't exist`：關閉 Serial Monitor，檢查 USB 傳輸線，再試一次。
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`：`data` 裡有檔名超過 30 個字元。
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`：IDE 中選錯了開發板。

    更多內容請見附錄 B。

8. 重新開啟 **Tools → Serial Monitor**。
9. 按下 ESP32 的 **EN**（重置）鍵。
10. 確認 ESP32 載入 `config.yaml` 並進入 WiFi 設定模式：

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 開機並載入 config.yaml。](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## 設定機器人的 WiFi

在設定（AP）模式下，ESP32 會建立自己的熱點 `KAIA.AI`。連上這個熱點，透過網頁告訴機器人你的 WiFi 名稱和密碼，以及執行 ROS2 軟體的電腦的 IP 位址。

1. 在 AP 模式下，ESP32 的藍色活動 LED 會**恆亮**。

   ![活動 LED 恆亮：AP 模式。](yt:tKfVU1n5TjA@4:04)

   | 活動 LED | 機器人正在做什麼 |
   |---|---|
   | 恆亮 | AP 模式，等待 WiFi 設定 |
   | 慢速閃爍，每秒一次 | 正在連線到你的 WiFi |
   | 非常慢速閃爍，每 20 秒一次 | 已連上 WiFi，正在連線到執行 ROS2 的電腦 |
   | 快速閃爍 | 已連上執行 ROS2 的電腦 |

2. 在電腦上的 PowerShell 或 `cmd.exe` 中執行：

    ```
    ipconfig
    ```

3. 記下 **Wireless LAN adapter Wi-Fi** 下方的 **IPv4 Address**（影片中是 `192.168.1.113`），不要用 VMware 或其他虛擬網路卡的位址。

   ![記下 Wi-Fi 網路卡的 IPv4 Address。](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. 把電腦連上開放的 **KAIA.AI** 網路。

   ![連上 KAIA.AI。](yt:tKfVU1n5TjA@4:34)

5. 用瀏覽器開啟 `http://192.168.4.1`，進入 **Kaia.ai Robot Configurator**。

   ![Kaia.ai Robot Configurator。](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. 在 **SSID 2.4GHz** 輸入你的 WiFi 名稱，在 **WiFi Password** 輸入密碼。
7. 在 **Local PC IPv4** 輸入步驟 3 記下的電腦 IPv4 位址，按一下 **Connect**。

   ![填入 WiFi 和電腦 IP，再按一下 Connect。](yt:tKfVU1n5TjA@5:06)

!!! warning "只能用 2.4 GHz WiFi"
    ESP32 無法使用 5 GHz。如果你的路由器有分開的網路名稱，請輸入 2.4 GHz 那一個（影片中是 `NETGEAR48`，不是 `NETGEAR48_5G`）。

8. 頁面顯示 **Connecting to WiFi...** 和已儲存的設定（`dest_port 8888` 是機器人連到你電腦時使用的連接埠）。機器人把設定存到 `/network.yaml`，重新啟動後連上你的 WiFi：

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![機器人重新啟動，並連上了你的 WiFi。](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. 繼續之前，確認你的電腦已經重新連回你的 WiFi。

!!! note "如果電腦的 IP 位址改變了"
    例如路由器重新啟動後，機器人能連上 WiFi，卻找不到電腦。請重設機器人的 WiFi 設定（見本章最後），再輸入新的位址。

## 在電腦上啟動機器人軟體

1. 確認 Docker Desktop 正在執行。

   ![Docker Desktop 必須在執行中。](yt:tKfVU1n5TjA@5:30)

2. 確認 X 伺服器正在執行；它負責把機器人軟體的視窗（RViz）顯示在你的桌面上。影片中用的是以 XLaunch 啟動的 VcXsrv：把 **Display number** 設為 `0`，然後一路按 **Next** 直到 **Finish**。

   ![在 XLaunch 中把 Display number 設為 0。](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. 開啟 Windows PowerShell，啟動機器人軟體的容器：

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![啟動 kaiaai/kaiaai:iron 容器。](yt:tKfVU1n5TjA@5:54)

   提示字元會變成類似 `root@6028bbee19de:/ros_ws#` 的樣子：這是容器內的 Linux shell。機器人透過 8888/udp 連接埠與電腦溝通，所以設定是 `dest_port 8888`。

!!! tip "如果 docker run 失敗"
    - `error during connect: ... dockerDesktopLinuxEngine ...`：啟動 Docker Desktop。
    - `Conflict. The container name "/makerspet" is already in use`：上次的容器還在執行。執行 `docker container stop makerspet` 後再試一次。下次離開每個 shell 時請輸入 `exit`，不要直接關閉視窗。
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`：重新啟動電腦。

## 機器人上電測試與馬達測試

1. 開啟 Arduino 的 Serial Monitor，觀察機器人的訊息。
2. 把機器人架高（例如放在小盒子上），讓車輪能自由轉動。

   ![車輪懸空。](yt:tKfVU1n5TjA@6:10)

3. 把電源開關**打開**，按下 **EN**。機器人會連上你的 WiFi，並嘗試連到你的電腦（`Connecting to Micro-ROS agent 192.168.1.113 ...`）。如果 WiFi 連線失敗，再按一次 **EN**。
4. 在容器的 shell 中執行：

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![執行實體機器人的 launch 檔。](yt:tKfVU1n5TjA@6:26)

5. 機器人連線成功，Serial Monitor 會定期印出狀態：

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![機器人在 Serial Monitor 中回報狀態。](frames/telem_robot_status.jpg)

6. 活動 LED 現在會快速閃爍。

!!! tip "看懂狀態列"
    `Telem` 顯示光達轉速、車輪轉速、電池電壓和 WiFi 訊號強度（RSSI）。**LiDAR RPM 不能是零。**如果一直是 `0.00`，請檢查光達的導線，並確認 `config.yaml` 與你的光達相符（預設是 LD14P）。

!!! update "影片錄製後的更新：防毒軟體"
    防毒軟體可能會阻擋機器人連到你的電腦。我的 Avast 從 2025 年 12 月開始封鎖這些連接埠。如果機器人連上了 WiFi，卻一直連不到電腦，試著停用你的防毒軟體。

!!! tip "連上了 WiFi，卻連不到電腦？"
    如果 `Connecting to Micro-ROS agent ...` 一直重複，沒有出現 `success`：

    - 確認容器中的 `physical.launch.py` 正在執行。
    - 確認機器人和電腦在同一個網路上，而且該網路沒有禁止裝置之間互相通訊（「用戶端隔離」）；咖啡廳、餐廳和大學的網路常常會這樣做。
    - 確認電腦的 IP 位址沒有改變。
    - 確認電腦接受來自區域網路的連入連線，而且防毒軟體沒有阻擋（見上方的方框）。

    更多內容請見附錄 B。

7. 在 Windows Terminal 中按 **Alt+Shift+-**，把視窗水平分割，開出第二個 PowerShell 窗格。
8. 在新窗格內按一下，在執行中的容器裡開啟另一個 shell：

    ```
    docker exec -it makerspet bash
    ```

9. 執行遙控程式：

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![容器中的第二個 shell 執行 teleop_keyboard。](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "進階：指令歷史"
    在容器的 shell 中，按**上**、**下**方向鍵可以逐一叫出常用的機器人指令。這些指令是在建置 Docker 映像檔時預先載入 bash 歷史紀錄的。

10. 選取遙控窗格，驅動車輪：
    - 連續按 **w**，向前加速到最高速。在 Serial Monitor 中觀察車輪 RPM 上升。
    - 按幾次 **x**，減速並倒退。
    - 按 **space**（空白鍵）停止，再按 **d** 向右原地旋轉。
    - 按 **space** 停止，再按 **a** 向左原地旋轉。
    - 按 **space** 停止。

    ![車輪以最高速轉動。](yt:tKfVU1n5TjA@7:12)

如果兩個車輪都往正確的方向轉，馬達就沒問題。如果有車輪不轉、轉錯方向，或只會全速轉，請見附錄 B。

## 檢查光達

1. 關閉電源，拔掉 USB 傳輸線。
2. 用**內六角圓頭 M3 螺絲**把光達重新裝回光達支柱上。

   ![把光達裝回去。](yt:tKfVU1n5TjA@7:48)

3. 在任一個 PowerShell 窗格內按一下，按 **Alt+Shift+-** 分割它。如果新窗格開在錯誤的位置，在裡面輸入 `exit` 再試一次。
4. 開啟另一個容器 shell，啟動光達視覺化：

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![第三個 shell 開啟 RViz。](yt:tKfVU1n5TjA@8:14)

   會開啟一個空白的 RViz 視窗。

5. 打開機器人的電源。RViz 中的白點就是光達看到的東西；紅色箭頭表示機器人面對的方向。

   ![RViz 中的即時光達掃描。](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz 沒有開啟？"
    `could not connect to display host.docker.internal:0.0` 表示 X 伺服器沒有在執行。啟動它（display number 設為 0），再重新執行指令。

!!! note
    透過 WiFi 傳輸時，偶爾出現 `message(s) lost` 和 `RESULT_CRC_ERROR` 是正常的。想讓它們少出現，請讓機器人有良好的 WiFi 訊號，並在機器人執行時保持網路清閒：例如，不要在同一個 WiFi 上用其他電腦或手機看串流影片。

## 關機

1. 關閉機器人的電源。
2. 在每個 shell 中按 **Ctrl+C**。
3. 在每個 shell 中輸入 `exit`。離開 `docker run` 的 shell 會停止容器，而 `--rm` 會刪除它，讓下次可以再用同一個名稱。

接下來，你要為你家建圖，並讓機器人自主導航、繞過障礙物。

## 重設機器人的 WiFi 設定

要更換 WiFi 網路或電腦的 IP 位址：

1. 讓 ESP32 通電（USB 或電池）。
2. 按下 **EN**，然後在 1 秒內按住 **BOOT**。LED 會非常快速地閃爍。
3. 繼續按住，直到 LED 變成恆亮。
4. 放開 **BOOT**。ESP32 會重新開機進入 AP 模式；照上面的方法重新設定 WiFi。

<div class="pair" markdown="1">
![按下 EN，再按住 BOOT。](yt:tKfVU1n5TjA@9:16)
![放開 BOOT：WiFi 設定模式。](yt:tKfVU1n5TjA@9:24)
</div>

完整的說明文件與疑難排解：[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) 和附錄 B。
