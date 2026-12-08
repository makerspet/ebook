# 2. 在 Windows 電腦上安裝軟體

影片（英文）：[Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

本章分成兩部分。首先，安裝 Arduino IDE、ESP32 工具鏈和機器人韌體，並確認韌體能編譯成功。接著，安裝控制機器人的電腦端軟體：ROS2 在 Linux 上執行，所以你要加裝 WSL2、Docker Desktop、X 伺服器（用來顯示 Linux 的圖形介面程式）和 PowerShell，再下載機器人軟體的映像檔。

你需要一台 Windows 10（或更新版本）電腦，至少 8 GB 記憶體，並能連上網路；這一章還用不到機器人。下載的檔案很大，過程中也要重新啟動電腦幾次。

!!! note
    如果你用的是 Ubuntu Linux，請直接跳到第 8 章。如果只想玩模擬（第 6 章），可以跳過 Arduino 的部分：安裝 WSL2、Docker Desktop、X 伺服器和 PowerShell，再下載 Docker 映像檔即可。

!!! tip "要用哪一版 Arduino IDE？"
    Arduino IDE 2.x 和 1.8.19 都能用。我推薦 **1.8.19**：它久經考驗，而且已經凍結不再更新，不會突然改變；2.x 則讓我頭痛過幾次。本章先介紹 2.x，再介紹 [1.8.19](#if-you-prefer-arduino-ide-1-8-19)。

## 安裝 Arduino IDE 2

1. 在 arduino.cc 開啟 **Software**，在 **Arduino IDE 2.x** 下方下載第一個 **Windows** 選項（Win 10 and newer, 64 bits）。影片中使用的是 Arduino IDE 2.3.4。
   ![Arduino IDE 2 的下載選項。](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. 執行安裝程式，全部使用預設值，然後啟動 IDE。如果 Windows 防火牆跳出詢問，按一下 **Allow**（允許）。

## 加入 Espressif ESP32 工具鏈

機器人的大腦是一顆 ESP32，所以 IDE 需要 Espressif 的 ESP32 編譯器和 SDK。

1. 開啟 **File → Preferences**。在 **Additional boards manager URLs** 貼上這個網址，然後按一下 **OK**：

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences：貼上 Espressif 的網址，按一下 OK。](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. 開啟 **Tools → Board → Boards Manager**（開發板管理員）。
3. 搜尋 `Espressif`。在 **esp32 by Espressif Systems** 選擇 **2.0.17** 版（不是最新版），按一下 **INSTALL**。接著關閉 IDE。
   ![選擇 2.0.17 版。](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "影片錄製後的更新"
    ESP32 開發板套件請維持在 **2.0.17**：

    - 不要用 **2.0.15**：它的 HardwareSerial 有問題，韌體能編譯，但光達收不到任何資料。2.0.16 以上都能用，推薦 2.0.17。
    - 不要用 **3.x**：它移除了韌體會用到的 `ledcAttachPin`/`ledcSetup`。

## 下載機器人韌體專案 {: #download-the-robot-firmware-project }

1. 前往 [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware)，按一下 **Releases**。
   ![kaiaai/firmware 儲存庫；Releases 在右側。](yt:IOQBNl0O_tI@1:34)
2. 在最新版本中展開 **Assets**，下載 **Source code (zip)**。
   ![下載 Source code (zip)。](yt:IOQBNl0O_tI@1:38)
3. 開啟 ZIP 檔（撰寫本書時是 `firmware-0.8.6.zip`），進入其中的 `firmware-*` 資料夾。裡面有 `.arduinoIDE`、`kaiaai-esp32`、`libraries`、`tools` 和幾個檔案。
   ![firmware-* 資料夾的內容。](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. 把該資料夾裡的**所有內容**複製到你的 Arduino sketch 資料夾，通常是 `Documents\Arduino`。這樣就安裝好韌體專案，以及它需要的、經過測試的程式庫版本。
   ![把所有內容複製到 sketch 資料夾。](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    你的 sketch 資料夾位置顯示在 **File → Preferences** 的 **Sketchbook location**。如果有使用 OneDrive，它可能在 OneDrive 底下，就像影片中那樣。

## 安裝 Arduino IDE 外掛

`arduino-spiffs-upload` 外掛之後會用來把機器人的設定檔上傳到 ESP32。

1. 在 ZIP 檔中，進入 `.arduinoIDE`，再進入 `plugins`。
2. 把裡面的所有內容複製到你的 Arduino IDE 外掛資料夾（如果沒有就自己建立）：

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    把 `YourUserName` 換成你的 Windows 使用者名稱。

    ![把 arduino-spiffs-upload-1.1.5.vsix 複製到你的 .arduinoIDE\plugins 資料夾。](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## 編譯韌體

1. 啟動 Arduino IDE。如果它提示更新程式庫或開發板，按一下 **LATER**。較新的版本可能導致編譯失敗。
   ![遇到更新提示時按一下 LATER。](yt:IOQBNl0O_tI@2:20)
2. 開啟 **File → Open**，從你的 sketch 資料夾開啟 `kaiaai-esp32` sketch。
3. 按一下開發板選單，選擇 **Select other board and port**，搜尋 `doit`，選擇 **DOIT ESP32 DEVKIT V1**，再按一下 **OK**。編譯時不需要選連接埠。
   ![選擇 DOIT ESP32 DEVKIT V1。](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. 按一下 **Verify**（打勾圖示）。編譯可能要花幾分鐘，最後應該沒有錯誤，並顯示記憶體使用摘要。
   ![韌體編譯完成。](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "影片錄製後的更新"
    Arduino IDE 2.x 的 Library Manager（程式庫管理員）可能會悄悄把內附的 `MotorController` 和 `PID` 程式庫，換成其他作者的同名程式庫，造成像 `use of deleted function MotorController()` 或 `ledcAttachPin was not declared` 這樣的錯誤。為了避免這種情況，請把 `Documents\Arduino\libraries` 裡的 kaiaai 程式庫改名（例如改成 `MotorController_kaia`）。

!!! tip "編譯錯誤：`#error This code runs on ESP32`"
    沒有選擇 ESP32 開發板。請照步驟 3 選擇。如果清單裡沒有任何 ESP32 開發板，請先加入 Espressif 工具鏈。

## 如果你偏好 Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

用這一節取代 IDE 2；否則直接跳到[安裝 Windows WSL2](#install-windows-wsl2)。

1. 在 arduino.cc 的 **Software** 頁面，於 **Legacy IDE (1.8.X)** 下方下載 Windows 版（Win 7 and newer）的 **Arduino IDE 1.8.19**。安裝並啟動它。
   ![Legacy IDE 區塊中的 Arduino IDE 1.8.19。](yt:IOQBNl0O_tI@2:56)
2. 在 **File → Preferences** 中，把同一個 Espressif 網址貼到 **Additional Boards Manager URLs**。在 **Tools → Board → Boards Manager** 中搜尋 `esp32`，選擇 **esp32 by Espressif Systems** 的 **2.0.17** 版，按一下 **Install**。

<div class="pair" markdown="1">
![IDE 1.8.19 的 File → Preferences。](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager：esp32 2.0.17。](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. 照[下載機器人韌體專案](#download-the-robot-firmware-project)的做法，把韌體專案複製到 `Documents\Arduino`。在 IDE 1.8.19 中，複製過去的 `tools` 資料夾會加入 **Tools → ESP32 Sketch Data Upload**；可以跳過外掛的步驟。
4. 開啟 **File → Open**，開啟 `Documents\Arduino\kaiaai-esp32`。
5. 開啟 **Tools → Board → ESP32 Arduino**，選擇 **ESP32 Dev Module**。
   ![選擇 ESP32 Dev Module。](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. 按一下 **Verify**。可能要花幾分鐘，最後應該沒有錯誤。
   ![在 Arduino IDE 1.8.19 中編譯。](yt:IOQBNl0O_tI@4:16)

## 安裝 Windows WSL2 {: #install-windows-wsl2 }

控制機器人的軟體 ROS2 在 Linux 上執行。WSL2（Windows Subsystem for Linux）讓你在 Windows 電腦上執行 Linux。

1. 按一下 **Start**，輸入 `cmd`，在 **Command Prompt** 上選擇 **Run as administrator**（以系統管理員身分執行）。
   ![以系統管理員身分執行命令提示字元。](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. 執行這個指令，等它顯示成功：

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 安裝完成；重新啟動以完成安裝。](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. 重新啟動電腦。

!!! update "影片錄製後的更新"
    如果 WSL2 安裝失敗，請依照 learn.microsoft.com 上微軟的 WSL 安裝與疑難排解說明處理。最後的辦法是在虛擬機器中執行 Ubuntu（附錄 A），不過依我的經驗，這會讓 ROS2 變得遲鈍。

## 安裝 Docker Desktop

Docker 能一次安裝並執行一大批機器人軟體。

1. 前往 docs.docker.com/desktop/install/windows-install/，下載 **Docker Desktop for Windows - x86_64**（適用一般的 Intel 或 AMD 電腦）。
   ![下載 x86_64 安裝程式。](yt:IOQBNl0O_tI@4:54)
2. 執行 `Docker Desktop Installer.exe`，保持勾選 **Add shortcut to desktop**，按一下 **OK**。
3. 出現 **Installation succeeded** 時，按一下 **Close and restart**。
   ![按一下 Close and restart。](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop 個人使用免費；較大型企業的商業使用需要付費訂閱。

## 安裝 X 伺服器

X 伺服器會把 Linux 機器人軟體的圖形介面（例如地圖畫面）顯示在你的 Windows 桌面上。影片中使用的是 VcXsrv。

1. 前往 [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/)，按一下 **Download**。
   ![從 SourceForge 下載 VcXsrv。](yt:IOQBNl0O_tI@5:34)
2. 執行 `vcxsrv` 安裝程式，使用預設的元件和資料夾。

## 啟動 Docker Desktop 和 X 伺服器

1. 從桌面圖示啟動 **Docker Desktop**。不需要帳號：在登入畫面和問卷調查上按一下 **Skip**。Docker Engine 啟動後，關閉視窗即可；引擎會繼續執行。

![Docker Engine 啟動中。](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. 從桌面啟動 **XLaunch**。在 **Display settings** 中，把 **Display number** 設為 `0`（零），保留 **Multiple windows**，按一下 **Next**。其餘全部使用預設值，最後按一下 **Finish**。
   ![把 Display number 設為 0。](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    每次電腦重新啟動後，都要先啟動 X 伺服器，再開啟任何機器人圖形介面。如果 RViz 或其他 ROS2 圖形介面顯示 `could not connect to display`，表示 X 伺服器沒有在執行。

## 安裝 PowerShell

你會在 PowerShell 中輸入機器人的 Docker 指令。

1. 前往 [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell)，按一下 **Releases**。
   ![開啟 PowerShell 的 Releases 頁面。](yt:IOQBNl0O_tI@6:22)
2. 在最新版本的 **Assets** 中，下載 `PowerShell-<version>-win-x64.exe`（影片中是 `PowerShell-7.5.0-win-x64.exe`）。
   ![下載 win-x64.exe 檔案。](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. 執行安裝程式。
4. 按一下 **Start**，輸入 `powershell`，啟動 **PowerShell 7 (x64)**。把它釘選到工作列。
   ![是 PowerShell 7 (x64)，不是舊版的 Windows PowerShell。](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## 下載機器人軟體映像檔

1. 確認 Docker Desktop 正在執行。
2. 在 PowerShell 中輸入：

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![在 PowerShell 中執行 docker pull。](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. 映像檔很大。下載完成時，PowerShell 會顯示 `Status: Downloaded newer image for kaiaai/kaiaai:iron`。
   ![映像檔下載完成。](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` 失敗並顯示 `error during connect`"
    像這樣的錯誤：

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    表示 Docker 引擎沒有在執行。啟動 Docker Desktop，等引擎啟動後再試一次。

!!! update "影片錄製後的更新"
    另外也有 ROS2 Jazzy 映像檔 `kaiaai/kaiaai:jazzy`。本書使用的是 Iron 映像檔 `kaiaai/kaiaai:iron`。

軟體安裝完成。接下來，你要上傳韌體，並完成機器人的上電測試。
