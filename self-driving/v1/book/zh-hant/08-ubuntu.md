# 8. 改用 Ubuntu 電腦

影片（英文）：[Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

本章在執行 **Ubuntu 22.04** 的電腦上重做第 2 章和第 3 章。不同之處：你要讓自己的使用者帳號能存取序列埠、安裝 ESP32 上傳工具需要的兩個 Python 元件、用 Docker Engine 取代 Docker Desktop，並把你的 X11 顯示畫面分享給容器，而不是執行 X 伺服器。和 Windows 相同的步驟只簡短帶過，並請你回頭參考第 3 章。

請預留大約一小時，外加下載 Docker 映像檔的時間。你需要組裝好的機器人、一條連接 ESP32 的 USB 傳輸線，以及一個 2.4 GHz WiFi 網路。

![在 Ubuntu 22.04 上安裝軟體並完成上電測試。](yt:fHPyjVdTNg4@0:21)

## 安裝 Arduino IDE 1.8.19

1. 在 arduino.cc 點選 **Software**，捲動到 **Legacy IDE (1.8.X)**，下載 **Linux 64 bits** 版的 **Arduino IDE 1.8.19**。（點 **Just download** 可略過捐款。）

   ![下載 64 位元 Linux 版的 Legacy IDE 1.8.19。](yt:fHPyjVdTNg4@0:38)

2. 開啟終端機：點選 **Apps** 格狀圖示，輸入 `terminal`，在 Terminal 圖示上按右鍵，選擇 **Add to Favorites**（加入我的最愛）。
3. 解壓縮檔案（按 **Tab** 可自動補完檔名）：

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![解壓縮 Arduino 檔案。](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. 執行安裝腳本。它會安裝到整個系統，所以會要求輸入你的密碼：

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![安裝腳本最後顯示「done!」。](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. 在 **Apps** 中把 **Arduino IDE** 加入我的最愛，然後啟動它。

## 加入 ESP32 工具鏈

與第 3 章相同。

1. 在 **File → Preferences** 中，把下面這行貼到 **Additional Boards Manager URLs**：

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![加入 Espressif 開發板網址。](yt:fHPyjVdTNg4@1:58)

2. 在 **Tools → Board → Boards Manager**（開發板管理員）中，把 **Type** 設為 **Contributed**，找到 **esp32 by Espressif Systems**，選擇 **2.0.17**，再點選 **Install**。

   ![安裝 esp32 2.0.17 版。](yt:fHPyjVdTNg4@2:12)

3. 選擇 **Tools → Board → ESP32 Arduino → ESP32 Dev Module**。

   ![選擇 ESP32 Dev Module。](yt:fHPyjVdTNg4@2:25)

!!! update "影片錄製後的更新"
    請維持使用 ESP32 開發板套件 **2.0.17**。2.0.15 的 HardwareSerial 有問題：韌體可以編譯，但光達收不到任何資料。3.x 移除了韌體需要的 `ledcAttachPin`/`ledcSetup`。

## 取得序列埠存取權限並安裝 pyserial

在 Ubuntu 上，只有 `dialout` 群組的成員能開啟序列埠，而 ESP32 上傳工具（`esptool.py`）還需要兩項 Python 修正。

1. 把你的使用者加入 `dialout`（影片中的 `YOUR_USERNAME` 是 `ilia`）：

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **重新啟動電腦**，讓群組設定生效。

3. 安裝 pip 和 Python 序列埠程式庫：

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial 安裝完成。](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   如果出現 `pyserial-miniterm` 和 `pyserial-ports` 不在 PATH 中的警告，可以忽略；Arduino IDE 不會用到它們。

!!! tip "上傳失敗，出現「No module named 'serial'」"
    沒有 pyserial 時，上傳會以 `ModuleNotFoundError: No module named 'serial'` 和 `Error compiling for board ESP32 Dev Module.` 結束。執行上面兩行指令，再上傳一次。

## 下載韌體並複製到 sketchbook

1. 在 [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) 點選 **Releases**，展開最新版本下方的 **Assets**，下載 **Source code (tar.gz)**。

   ![下載最新版的韌體。](yt:fHPyjVdTNg4@3:21)

2. 解壓縮，並把內容複製到你的 sketchbook 資料夾 `~/Arduino`。影片使用的是 0.8.4 版；請換成你下載的檔案版本號碼：

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` 應該列出 `kaiaai-esp32`（sketch）、`libraries`、`LICENSE`、`README.md` 和 `tools`。`tools` 裡有供 **ESP32 Sketch Data Upload** 使用的 **ESP32FS** 外掛，所以和 Windows 不同，你不需要另外安裝 SPIFFS 外掛。

3. ESP32 上傳工具會呼叫 `python`，但 Ubuntu 22.04 只有 `python3`。建立連結：

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![韌體已複製，python 連結也已建立。](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    如果出現 `ln: failed to create symbolic link '/usr/bin/python': File exists`，代表連結已經存在（例如來自 `python-is-python3`）；跳過這一步即可。

## 上傳韌體

1. 重新啟動 Arduino IDE，讓它載入新的程式庫和 ESP32FS。
2. 開啟 `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino`（**File → Open**）。
3. 接上機器人**之前**，先記下 **Tools → Port** 中有哪些連接埠。我的電腦上只有 `/dev/ttyS0`，這是內建的序列埠。

   ![接上之前，只列出 /dev/ttyS0。](yt:fHPyjVdTNg4@4:23)

4. 在機器人電源開關**關閉（OFF）**的狀態下接上 ESP32。
5. 在 **Tools → Port** 中選擇新出現的連接埠，通常是 `/dev/ttyUSB0`。

   ![選擇 /dev/ttyUSB0。](yt:fHPyjVdTNg4@4:39)

    !!! tip
        也可以在接上前後各執行一次 `ls /dev/ttyUSB*`；新出現的項目就是你的機器人。

6. 點選 **Upload**。輸出顯示 `Connecting....` 時，按住 **BOOT** 鍵 3–5 秒。

   ![IDE 連線時按住 BOOT 3–5 秒。](yt:fHPyjVdTNg4@4:50)

## 上傳設定資料

sketch 的 `data` 資料夾裡有 YAML 檔，描述電路板的 ESP32 腳位和機器人的特性（底盤和車輪直徑、輪距、馬達類型、編碼器脈衝數等）。

1. 按 **Ctrl+K**（**Sketch → Show Sketch Folder**），開啟 `data` 資料夾。
2. 保留對應你的電路板和機器人的 YAML 檔，刪除其他 `config*.yaml` 檔。BLD-120MM-PACK（Mini 車體、BDC-30P 電路板）請保留 `config_mini_bdc_30p.yaml`。

   ![保留 config_mini_bdc_30p.yaml。](yt:fHPyjVdTNg4@5:12)

3. 把它重新命名為 `config.yaml`。

   ![重新命名為 config.yaml。](yt:fHPyjVdTNg4@5:22)

4. 拔下 ESP32，再重新接上。
5. 選擇 **Tools → ESP32 Sketch Data Upload**，連線時按住 **BOOT** 3–5 秒。

   ![Tools → ESP32 Sketch Data Upload。](yt:fHPyjVdTNg4@5:41)

6. 完成後，拔下 ESP32 再重新接上。

!!! update "在 Ubuntu 上 SPIFFS 上傳失敗"
    Ubuntu 的 SPIFFS 外掛有時會建好映像檔（`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`），接著沒有嘗試上傳就印出 `SPIFFS Upload failed!`。遇到這種情況，請先從 Windows 電腦上傳一次資料（第 3 章），之後再繼續使用 Ubuntu。

## 設定機器人的 WiFi

1. 以 **115200** 鮑率開啟 **Tools → Serial Monitor**（序列埠監控視窗）。你應該會看到韌體版本、`SPIFFS mounted successfully`、`/config.yaml found; loaded OK` 和 `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`。
2. 複製你電腦的 IP 位址（注意是大寫的 `I`）：

    ```bash
    hostname -I
    ```

   ![WiFi 設定已就緒（上）；電腦的 IP 位址（下）。](yt:fHPyjVdTNg4@6:21)

    !!! note
        如果印出好幾個位址（其中一個可能是 Docker 的），請使用你家網路的位址，例如 `192.168.1.x`。

3. 讓電腦連上 **KAIA.AI** WiFi 網路。
4. 用瀏覽器開啟 `http://192.168.4.1`，輸入你的 2.4 GHz **SSID 2.4GHz** 和 **WiFi Password**，把電腦的 IP 貼到 **Local PC IPv4**，然後點選 **Connect**。

   ![Kaia.ai Robot Configurator 頁面。](yt:fHPyjVdTNg4@6:51)

5. 讓電腦重新連回你的區域 WiFi。
6. 在 Serial Monitor 中，機器人會印出 `Connecting to WiFi ...`；如果一直卡住，請按 **EN**（重置）鍵。連上之後，它會載入 `/network.yaml`，印出電路板和光達型號，並帶著你電腦的 IP 重複印出 `Connecting to Micro-ROS agent 192.168.1.139 ...`。這是正常的：ROS 2 還沒有執行。

   ![機器人連上你的 WiFi 網路。](yt:fHPyjVdTNg4@7:28)

## 安裝 Docker Engine

1. 開啟 Docker 的 [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) 頁面。
2. 在 **Install using the apt repository** 下，複製第 1 步（*Set up Docker's apt repository*），在終端機中執行。請直接從 Docker 的頁面複製，因為他們會更新內容。

   ![從 Docker 的頁面複製第 1 步。](yt:fHPyjVdTNg4@7:51)

3. 執行第 2 步（*Install the Docker packages*）。錄製影片時，指令是：

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![安裝 Docker 套件。](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. 測試一下；你應該會看到 **Hello from Docker!**：

    ```bash
    sudo docker run hello-world
    ```

   ![Docker 安裝完成。](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    這裡的每個 `docker` 指令都以 `sudo` 開頭。如果不想加 `sudo`，請參考 Docker 的 [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/)。

## 下載機器人軟體映像檔

1. 讓 [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) 停在 **Launch ROS2/Kaia.ai (Docker only)** 區塊；那裡標示 `# Ubuntu` 的指令就是下面這些。
2. 下載映像檔（有好幾 GB）：

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![下載 kaiaai/kaiaai:iron。](yt:fHPyjVdTNg4@8:54)

## 安裝 Terminator

**Terminator** 能把一個視窗分割成你需要的三、四個 shell。

1. 安裝：

    ```bash
    sudo apt install terminator
    ```

   ![安裝 Terminator。](yt:fHPyjVdTNg4@9:13)

2. 把 **Terminator** 加入我的最愛，然後啟動它。
3. 按 **Ctrl+Shift+O**（或按右鍵選 **Split Horizontally**），把它分割成兩個窗格。

   ![Ctrl+Shift+O 分割視窗。](yt:fHPyjVdTNg4@9:37)

## 啟動機器人軟體

1. 在**上方**窗格啟動容器（這是第 3 章 `docker run` 的 Ubuntu 版本）：

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   和 Windows 版相比：

   - `-v ~/maps:/root/maps` 把地圖存在 `~/maps`，而不是 `c:\maps`。
   - `-p 8888:8888/udp` 是機器人的 micro-ROS agent 連接埠；`-p 4430:4430/tcp` 是和 Windows 相同的額外連接埠。
   - `-e DISPLAY`、`-e QT_X11_NO_MITSHM=1`，以及 `/tmp/.X11-unix` 和 `${XAUTHORITY}` 這兩個 volume，讓 RViz 可以直接畫在你的桌面上，所以不需要 X 伺服器。

2. 在**下方**窗格，在容器裡開第二個 shell：

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![兩個窗格都在容器提示字元 root@...:/ros_ws#。](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## 機器人上電測試

從這裡開始，一切都和第 3 章一樣。

1. 在上方窗格啟動上電測試：

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROS agent 在連接埠 8888 上啟動。](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. 拔下 USB 傳輸線，如果你之前拆下了光達，把它裝回去，然後打開機器人電源（**ON**）。

3. 機器人連線後，上方窗格會印出遙測資料，光達開始旋轉。

   ![機器人連線後光達開始旋轉。](yt:fHPyjVdTNg4@10:41)

    !!! note
        偶爾出現的 `1 message(s) lost` 和 `RESULT_CRC_ERROR` 是遺失的 WiFi 封包，無害。如果它們不停捲動，或 RViz 卡住，請見附錄 B 的「頻繁出現 CRC 錯誤」。

4. 在下方窗格啟動鍵盤遙控：

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** 前進，**x** 後退，**a** 和 **d** 向左和向右轉，**space**（空白鍵）停止。

   ![下方窗格的鍵盤遙控。](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## 視覺化顯示機器人

1. 在上方窗格按右鍵，選擇 **Split Horizontally**，再開一個容器 shell：

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. 啟動視覺化：

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![三個窗格：上電測試、監看和遙控。](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz 會顯示光達掃描和一個紅色的方向箭頭。在遙控窗格駕駛機器人，看著掃描跟著移動。

   ![用 d、a 和空白鍵駕駛時的 RViz。](yt:fHPyjVdTNg4@11:44)

## 關閉

1. 關閉 RViz。
2. 在每個窗格按 **Ctrl+C**。
3. 在上方窗格輸入 `exit`。`--rm` 會移除容器，並結束其他 shell。關閉 Terminator。

   ![在每個窗格按 Ctrl+C，然後在上方窗格輸入 exit。](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

下次只要啟動容器、執行 `physical.launch.py`，再打開機器人電源即可。在後面的章節中，凡是出現 Windows 版 `docker run` 的地方，請改用本章的 `sudo docker run`。

!!! tip "在 Ubuntu 上建圖"
    容器中存到 `/root/maps` 的地圖，會出現在你電腦的 `~/maps`。做模擬時，拿掉 `-p 4430:4430/tcp`：

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## 其他選擇

**不使用 Docker 的 ROS 2。**在 Ubuntu 22.04 上，可以用 [github.com/kaiaai/install](https://github.com/kaiaai/install) 的兩個腳本安裝 ROS 2 Iron 和 Kaia.ai 套件。請以一般使用者身分執行；需要 `sudo` 時，它們會要求輸入密碼：

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

本章凡是執行 `sudo docker exec -it makerspet bash` 的地方，改成開一個一般的終端機即可。

**ROS 2 Jazzy。**Jazzy 映像檔 `kaiaai/kaiaai:jazzy` 在 Linux 上用 `start_jazzy.sh` 啟動：

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

不使用 Docker 時，請在 Ubuntu 24.04 上執行：

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy 映像檔：使用 --net=host 時，一定要加上 --ipc=host"
    Jazzy 映像檔透過共享記憶體傳遞 ROS 2 訊息，而 `start_jazzy.sh` 使用了 `--net=host`。在你自己使用 `--net=host` 的 `docker run` 中，請加上 `--ipc=host`。少了它，容器外的 ROS 2 節點（在你的電腦上，或在另一個 `--net=host` 容器中）看得到它的主題，卻收不到任何訊息。容器內的節點和機器人則不受影響。

**Raspberry Pi 和其他 ARM64 電路板。**Docker 映像檔只支援 x86-64。請在 Pi 上安裝 Ubuntu 22.04，執行上面兩個 Iron 腳本（或依照官方的 ROS 2 Iron Ubuntu .deb 安裝說明）。如果要用 Jazzy，請使用 Ubuntu 24.04 和那兩個 Jazzy 腳本。

**在 Windows 的虛擬機器中執行 Ubuntu。**如果 WSL2 無法使用，你可以在 Ubuntu 22.04 虛擬機器中照著本章操作。我不建議這麼做：依我的經驗，虛擬機器會讓 ROS 2 變得遲緩。你也可以從 Windows 上傳韌體（第 3 章），只在虛擬機器中執行 ROS 2。
