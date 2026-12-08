# 附錄 B. 疑難排解與常見問題

以下依症狀列出最常見的問題。最新版本請見 [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)。

到兩個地方找線索：

- **ESP32。**用 USB 連接它，以 115200 鮑率開啟 Arduino 的 Serial Monitor（序列埠監控視窗），然後按 EN（重置）鍵。韌體會印出它的設定、連線進度和遙測資料（見 B.9）。
- **ROS 2。**查看你啟動它的那個 shell 中的輸出。

## B.1 去哪裡尋求協助

如果本附錄沒有涵蓋你的問題，可以到這些地方發問：

- 支援論壇：[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)。
- [Maker's Pet Discord 伺服器](https://discord.gg/3y2JKz5T25)。

請附上你的 Serial Monitor 輸出、完整的 ROS 2 輸出、確切的 `docker run` 指令、系統環境（Windows 搭配 WSL、Ubuntu、虛擬機器）和接線照片。如果是導航問題，再加上 RViz 和終端機的螢幕錄影，以及用手機拍的機器人影片。

## B.2 電源與電池

### 電池接上了，卻沒有電

- 檢查電路板的 ON/OFF 開關。
- 檢查電池線是否接在正確的螺絲端子台上，而且接觸良好。量一下電路板電源端子的電壓。
- 檢查極性。**極性接反會燒毀電路板。**
- 在電池盒裡輕輕晃動電池。量每顆電池的電壓，以及電池盒端子的電壓。
- 檢查開關打開（ON）時，ESP32 的電源 LED 有沒有亮。

### 可以用 18650 鋰離子電池取代 6 顆 3 號電池嗎？

BDC-30P 電路板是為鹼性電池設計的，**板上沒有**充電電池的**保護電路**。如果你還是要用，120 mm 底板可以放得下 2 節的 18650 電池座：

- 使用串聯的**附保護板**電池（防短路、過電流、過充、過放等）。
- 把電池取出，用你自己的充電器充電。
- 機器人的持續電流最高約 3 A，峰值約 5 A；一般耗電量低得多（見[耗電量](#power-consumption)）。

把後方支柱裝在底板外側的備用孔，用兩顆 M3 平頭螺絲把電池座擋塊固定在電池後方，並使用與後方支柱位置相符的加寬版光達圍圈。

!!! warning
    使用充電電池的風險由你自行承擔。

!!! tip
    如果 18650 電池座撞到光達支柱，請對照第 1 章的 18650 改裝照片檢查組裝：後方支柱要裝在底板外側的備用孔。

### 馬達用的是多少電池電壓？（Vbat、Vmot、JP2）

電路板會把電池電壓（Vbat）**升壓**到馬達電壓（Vmot），需要大約 2 V 的餘裕：

- Vmot 為 12 V 時（JP2 短接，預設），Vbat 必須在約 6–10 V。3S 鋰聚合物電池（11.1 V）無法穩定運作；請使用 2S 電池組（約 7.4 V）。
- Vmot 為 24 V 時（JP2 斷開），Vbat 可以在約 6–21 V。

JP2 選擇的是 Vmot 輸出；它不會把電池的原始電壓直接送到馬達。

### 耗電量 {: #power-consumption }

測量條件：9 V 電池，ESP32 透過 WiFi 連接執行 ROS 2 的電腦（未接 USB），LDROBOT LD14P 光達運轉中，兩個 12 V N20 馬達，韌體 0.8.0-iron：

| 狀態 | 電池電流 |
|---|---|
| 兩個馬達都關閉 | 約 240 mA |
| 兩個馬達全速、空轉 | 約 430–450 mA |

## B.3 馬達與編碼器

### 馬達不轉，或動作怪怪的

先從機構和接線查起：

- 確認電路板支柱的凸片沒有碰到馬達（見圖）。被卡住的馬達可能會燒掉。
- 檢查開關是否打開（ON），電池是否接好、電量充足。
- **再檢查一次馬達的連接**，這是最常見的問題：
    - 馬達的接頭外殼可能會往上滑，脫離針腳。把它完全壓回去。
    - 確認馬達線接到正確的螺絲端子台。
    - 螺絲端子台裡的線可能斷掉或接觸不良。依照第 1 章的方法，做出可靠的連接。
- 檢查每個馬達上的綠色 LED。不亮代表編碼器沒有電：檢查電池、開關和兩端的線材連接。
- 別讓碎屑掉進齒輪箱；它會卡死齒輪，燒掉馬達。
- 馬達螺絲不要鎖太緊。彎曲的塑膠件（包括底板）可能會卡住齒輪或編碼器盤，燒掉馬達。
- 輕輕轉動磁鐵來帶動馬達的轉軸。它應該能自由轉動；如果轉不動，馬達或它的齒輪箱可能卡住了。
- 彎掉的編碼器感測器可能會碰到編碼器輪。把它們扳回去，確認磁鐵能自由旋轉。

![電路板支柱的凸片不能像這樣碰到馬達。](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

接著測試：在 ROS 2 中啟動遙控，按 **W** 讓馬達往前轉。

### 馬達完全不動

- 檢查有沒有線材擋住編碼器磁鐵。
- 檢查兩個馬達都沒有被機構卡死。
- 檢查 M1 和 M2 線是否牢牢接在電路板上。
- 檢查電池電量是否充足。

### 一個馬達正常，另一個不動

把兩個馬達對調（見第 1 章）。如果問題跟著馬達走，就是馬達或它的線有問題；如果問題留在同一側，請檢查那一側的電路板連接。

### 不論下什麼指令，馬達都朝同一方向全速旋轉

前進、後退和停止的結果都一樣。

- 對調該馬達的 ENCA 和 ENCB 編碼器線。
- 檢查兩條編碼器線都接得牢靠。

### 馬達只會全速旋轉，但會改變方向

可能是某條編碼器線接觸不良，可能在電路板端，也可能在馬達端。

### 兩個馬達都以同一個固定速度轉動，連按按鍵也不會變

通常是馬達接線問題。試著對調 M+ 和 M−，以及（或）ENCA 和 ENCB（[論壇 #63](https://github.com/makerspet/support/discussions/63)）。

### 馬達轉向相反，但其他反應都正常

先對調該馬達的 ENCA 和 ENCB 線，再對調它的 M1 和 M2 線。

### 馬達轉動不順

- 檢查有沒有接觸不良的線。
- 使用第三方馬達（不是 Maker's Pet 的）時，可能需要調整 `config.yaml` 中的馬達 PID 係數。

### 馬達速度突然改變

檢查馬達編碼器板上的焊點，把鬆脫的元件重新焊好。

![N20 編碼器板上焊得不好的霍爾感測器。](yt:jNF1pKFe9b8@0:02)

### 開機時、WiFi 還沒連上前，馬達就全速旋轉

有些 ESP32 的馬達驅動 GPIO 在開機或重置期間會浮接或變成 HIGH，讓馬達全速旋轉，直到韌體接手控制。這不是接線錯誤。在 `setup()` 的最開頭用 `digitalWrite(pin, LOW);` 把這些腳位拉到 LOW。

### 我的馬達不轉、不變速或停不下來（外接馬達驅動板）

使用獨立的馬達驅動板時，韌體會對驅動板的 IN1/IN2 輸入送出 PWM。TB6612FNG、DRV8871、DRV8833、DRV8835 和 L298N 都可以用。有兩件事一定要做：

1. **把驅動板的致能腳保持在 HIGH**，否則馬達不會動。TB6612FNG 要把 PWMA、PWMB 和 STBY 拉高；L298N 則是 ENA 和 ENB（用板上的跳線帽，或接到 5 V）。可以用接線把它們拉高，或在 `setup()` 開頭加上 `digitalWrite(PWMA, HIGH);`（其他腳位依此類推）。
2. **在 `config.yaml` 中設定驅動板類型**（這些驅動板用 `IN1_IN2`），並對應每個馬達的 GPIO。如果某個車輪轉向相反或停不下來，就對調該馬達的 `in1`/`in2`，或它的編碼器 `a`/`b`。

請參考 [TB6612FNG 實作範例](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/)、下方的電路圖（[論壇 #24](https://github.com/makerspet/support/discussions/24)）和[設定檔參考說明](https://blog.kaia.ai/kaiaai-configuration-file)（皆為英文）。在 ESP32 的限制範圍內，任何 GPIO 都可以選（[ESP32](https://makerspet.com/blog/esp32-gpio-limitations/)、[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)）。照這種方式接線的 L298N，不用修改韌體和 `config.yaml` 就能運作（[論壇 #77](https://github.com/makerspet/support/discussions/77)）。

![TB6612FNG 接到 30 針 ESP32 的接線；GPIO 編號只是範例。取自論壇 #24。](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### 使用內建控制器的 BLDC 馬達（ESC 型，FG 輸出）

五線式「ESC 型」BLDC 馬達內建驅動器，所以不需要外接 ESC。在 `config.yaml` 中設定 `motor.driver.type: PWM_CW` 和 `motor.encoder.type: FG`，然後對應每一側的 FG、PWM 和 CW GPIO。

- FG 只回報速度，不回報方向；方向由 CW/CCW 輸入決定。
- PID 大約需要 1000 PPR。PPR 太低的 FG 訊號會讓低速控制抖動。

!!! warning
    BLDC 馬達的 PWM 和 CW 輸入可能在內部上拉到 12 V 或 24 V，會損壞 ESP32。請使用邏輯電位轉換器。

### 可以用 IMU（BNO055、MPU6050）取代車輪編碼器嗎？

不行。韌體沒有內建 IMU 支援，而且馬達 PID 需要編碼器才能控制 RPM。你可以在沒有里程計的情況下建圖和導航（`navigation.yaml` 中的選項），但不能沒有編碼器。串流 IMU 資料是可行的，但並不簡單：WiFi/UDP 連線會漏掉一些高頻率的 IMU 封包。

## B.4 Arduino IDE：編譯與上傳

### 編譯失敗，出現「This code runs on ESP32」

```
aiaai-esp32:16:4: error: #error This code runs on ESP32
   #error This code runs on ESP32
    ^~~~~
In file included from /home/ilia/Arduino/kaiaai-esp32/kaiaai-esp32.ino:19:0:
robot_config.h:16:10: fatal error: SPIFFS.h: No such file or directory
 #include <SPIFFS.h>
          ^~~~~~~~~~
compilation terminated.
exit status 1
#error This code runs on ESP32
```

在 **Tools → Board → ESP32 Arduino** 下選擇你的開發板（通常是 ESP32 Dev Module）。如果沒有列出 ESP32 Arduino，請加入 Espressif 的 ESP32 開發板套件（第 2 章和第 8 章）。

### 應該用哪一版 ESP32 開發板套件？

請用 **2.0.17**。

- 不要用 2.0.15：它的 HardwareSerial 有問題，光達收不到任何資料。請用 2.0.16 或更新版本。
- 不要用 3.x：它移除了 `ledcAttachPin` 和 `ledcSetup`，韌體會無法編譯。

### 「use of deleted function MotorController()」或「ledcAttachPin was not declared」

Arduino IDE 2.x 的 Library Manager（程式庫管理員）可能會在你不知情的情況下，用同名的程式庫取代韌體附的 MotorController 和 PID 程式庫。把韌體的程式庫複製回你的 Arduino 程式庫資料夾，並重新命名（例如 `MotorController_kaia`）。

sketch 的 `#include` 行不需要修改：Arduino 是依標頭檔找程式庫，而不是依資料夾名稱。另一個做法是從頭重新安裝 Arduino IDE，不要安裝任何第三方程式庫，只使用韌體附的程式庫。

### 上傳失敗，出現「Failed to connect to ESP32: No serial data received」

上傳停在 `Connecting......`：

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

再試一次，一出現 `Connecting...` 就按住 ESP32 的 **BOOT** 鍵 3–5 秒，然後放開。上傳 sketch 資料（SPIFFS）時也一樣。有些開發板完全不需要按 BOOT。

### 在 Ubuntu 上上傳失敗：「No module named 'serial'」

```
Traceback (most recent call last):
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool.py", line 31, in <module>
    import esptool
  ...
  File "/home/ilia/.arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool/loader.py", line 30, in <module>
    import serial
ModuleNotFoundError: No module named 'serial'
exit status 1
Error compiling for board ESP32 Dev Module.
```

安裝 pyserial（第 8 章）：

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE 偵測不到 ESP32 的 COM 埠

- 確認 ESP32 有電，電源 LED 有亮。
- 換一條 USB 傳輸線試試。有些線**只能充電**，沒有資料線。
- ESP32 的 USB 轉序列晶片可能故障。把這塊 ESP32 拿到另一台電腦試試，也拿另一塊 ESP32 到你的電腦試試。

### SPIFFS 上傳失敗：「No port specified」或「Could not open COM3」

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

重新啟動 Arduino IDE，再試一次。

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **關閉 Serial Monitor**，這是最常見的原因；它會佔用連接埠。
- 確認 ESP32 已連接，而且它的 USB 序列埠正常運作。
- 換一台電腦，或換一塊 ESP32 試試。

### SPIFFS 上傳失敗：「SPIFFS_write error(-10010)」

```
SPIFFS_write error(-10010): unknown
error adding file!
```

sketch 的 `data` 資料夾中有檔名太長。檔名請保持在 30 個字元以內。

### SPIFFS 上傳失敗：「This chip is ESP32-S3 not ESP32」

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

在 Arduino IDE 中選擇正確的開發板。

### Arduino IDE 2.x 中沒有出現 SPIFFS 上傳指令

Arduino IDE 2.x 需要另外安裝 SPIFFS 上傳外掛（第 2 章）：把外掛 `.arduinoIDE` 資料夾裡的所有內容複製到 `C:\Users\<your user name>\.arduinoIDE\plugins\`，然後重新啟動 IDE。如果指令還是沒出現，請在 2.x 之外另外安裝 Arduino IDE 1.8.19 及其 SPIFFS 外掛（[論壇 #87](https://github.com/makerspet/support/discussions/87)）。

### 在 Ubuntu 上 SPIFFS 上傳莫名失敗

外掛建好映像檔，似乎沒有嘗試上傳，就失敗了：

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

請改從 Windows 電腦上傳 sketch 資料。有一位玩家在 Ubuntu 24.04 上用 Arduino IDE 1.8.19 每次都遇到這個問題；改用 Windows 上的 Arduino IDE 2.x 就成功了（[論壇 #70](https://github.com/makerspet/support/discussions/70)）。

### Serial Monitor 印出亂碼

- 把 Serial Monitor 設為 115200 鮑率。
- 按 ESP32 的 EN（重置）鍵。剛上傳完韌體時常會出現亂碼。

### 支援哪些 ESP32 開發板？

ESP32、ESP32-S3 和 ESP32-E。每一種在韌體的 [data 資料夾](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data)中都有對應的設定檔。套件的電路板使用預設的 [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)。

!!! warning
    在一般 ESP32 上使用 ESP32-S3 的設定檔（或反過來），可能會讓開發板每次開機都進入 WiFi 設定（AP）模式：兩種設定檔的重置按鍵 GPIO 不同，所以按鍵看起來一直被按著。

## B.5 WiFi 與連接執行 ROS 2 的電腦

### ESP32 活動 LED 代表的意思

| LED | 意義 |
|---|---|
| 恆亮 | AP 模式：ESP32 開啟自己的 `KAIA.AI` WiFi 熱點，供設定使用 |
| 慢閃，每秒一次 | 正在連接你的 WiFi |
| 極慢閃，每 20 秒一次 | 已連上 WiFi，正在連接執行 ROS 2 的電腦 |
| 快閃 | 已連上執行 ROS 2 的電腦 |

### 如何重設 WiFi 設定

要重新輸入 WiFi 名稱和密碼，或電腦的 IP 位址：

1. 讓 ESP32 通電（USB 或電池）。
2. 按 ESP32 的重置（EN）鍵。
3. 在一秒內按住 BOOT 鍵。LED 會非常快速地閃爍。
4. 繼續按住 BOOT，直到 LED 恆亮。
5. 放開 BOOT。ESP32 會重新啟動，進入 AP（WiFi 設定）模式。
6. 讓手機或電腦連上 `KAIA.AI` WiFi，開啟 `http://192.168.4.1`，輸入你的設定，然後點選 **Connect**。Connect 會儲存設定並重新啟動 ESP32；沒有另外的 Save 按鈕。

!!! tip
    連上 `KAIA.AI` 時，你可以在 `http://192.168.4.1/network.yaml`（WiFi 設定）和 `http://192.168.4.1/config.yaml`（電路板設定）查看 ESP32 儲存的內容（[論壇 #93](https://github.com/makerspet/support/discussions/93)）。

### ESP32 連不上 WiFi

- 檢查你輸入的 WiFi 名稱和密碼。
- 你的 WiFi 必須是 **2.4 GHz**；ESP32 不支援 5 GHz。
- 按 ESP32 的重置（EN）鍵。如果 WiFi 設定正確，這通常有幫助。
- 確認你上傳了符合你電路板的 `config.yaml`（見下一項）。
- 重設 WiFi 設定（見上文），重新輸入你的設定。

### ESP32 每次都進入 WiFi 設定：「BOOT button pressed」

ESP32 一直沒有連上你的 WiFi。相反地，每次啟動時，Serial Monitor 都顯示 BOOT 鍵被按下，ESP32 也開啟了 `KAIA.AI` 設定熱點，即使你根本沒有碰那個按鍵：

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

BOOT 鍵幾乎可以確定沒有問題。問題在於 sketch 資料裡的 `config.yaml` 不適用於你的電路板。韌體支援的各種電路板，BOOT 鍵使用的 GPIO 腳位不同。為其他電路板寫的設定檔，會指向你的電路板沒有使用的腳位，韌體就把那個腳位讀成一直被按住的按鍵。

解決方法：把符合你電路板的設定檔當作 sketch 資料上傳（第 3 章）。套件中的 Maker's Pet BDC-30P 驅動板搭配 Maker's Pet ESP32-E 30 針開發板，使用的是預設的 [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)。

### ESP32 連上了 WiFi，卻連不上執行 ROS 2 的電腦

Serial Monitor 一直印出 `Connecting to Micro-ROS agent ...`，卻沒有出現 `success`。

- 確認 `kaiaai/kaiaai:iron` 容器正在執行，而且你在容器內啟動了 `ros2 launch kaiaai_bringup physical.launch.py`。
- 確認機器人和電腦在同一個區域 WiFi 網路上。
- 咖啡廳、餐廳和大學的 WiFi 常會阻擋裝置之間互相通訊（「用戶端隔離」）。用手機熱點測試看看（[論壇 #69](https://github.com/makerspet/support/discussions/69)）。
- 確認電腦的防火牆允許來自區域網路的連入連線。
- 試著停用防毒軟體。（Avast 從 2025 年 12 月起開始封鎖這些連接埠。）
- 檢查電腦的 IP 位址是否變了。如果變了，重設 WiFi 設定，輸入新的位址。

- 最後的手段：在 `docker run` 指令中，把對外開放的連接埠綁定到電腦的 IPv4 位址。這解決了一位能 ping 到機器人的 Windows 使用者的問題（[論壇 #93](https://github.com/makerspet/support/discussions/93)）：

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### 頻繁出現 CRC 錯誤或「message(s) lost」

ROS 2 輸出中頻繁出現 `RESULT_CRC_ERROR` 和 `N message(s) lost`（以及 RViz 中的「queue full」卡頓），幾乎都是 WiFi 封包遺失，而不是光達故障。

- 讓機器人和電腦靠近 WiFi 路由器。
- 使用專用的 2.4 GHz 網路，機器人運作時避免大量使用 WiFi：串流影片、大型下載、雲端同步（例如 OneDrive）。
- 檢查電腦的 CPU 或記憶體是否不足，以及電池電量是否偏低。
- 讓 ESP32 的 PCB 天線上下方都和銅箔及其他電路板保持幾公分的距離，天線／USB 那一端朝外。不要把 ESP32 夾在光達和主電路板之間。最好選天線伸出板邊的模組。
- 如果只有一台機器人有這個問題，換一塊確定正常的 ESP32 試試。有些模組的發射能力較差（[論壇 #47](https://github.com/makerspet/support/discussions/47)）。

### Serial Monitor 中出現 Micro-ROS 錯誤

```
rmw_uros_sync_session() error 1
OK
UTC time Thu Jan  1 00:00:06 1970
rclc_node_init_default(pet) error 1
addROSParams() error 1
...
rclc_executor_spin_some() error 1
rcl_publish(telem_msg) error 300
rclc_executor_spin_some() error 1
...
```

按 ESP32 的重置（EN）鍵。

## B.6 電腦上的 Docker 與 ROS 2

### `docker run` 或 `docker pull` 失敗：「error during connect」

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker 引擎沒有在執行。啟動 Docker Desktop 後再試一次。

### `docker run` 失敗：「Ports are not available」

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

重新啟動你的 Windows 電腦。

### `docker run` 失敗：容器名稱「/makerspet」已被使用

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

上次的 `makerspet` 容器還在執行。停止它，然後再執行一次 `docker run`：

```
docker container stop makerspet
```

要避免這個情況，結束時請離開容器的所有 shell，而不是直接關掉 PowerShell 視窗。

### RViz 或其他圖形介面無法啟動：「could not connect to display」

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

在 Windows 上，啟動任何圖形介面之前，先啟動 X 伺服器。在 Ubuntu 上，檢查你用的是 Ubuntu 版的 `docker run` 指令（第 8 章），而不是 Windows 版。

### X11 怎樣都弄不好：改用 VNC 查看圖形介面

改用 VNC（例如在 Mac 上取代 XQuartz）；映像檔裡已經有 TigerVNC 和 Xfce。啟動容器和 VNC 伺服器，再用 VNC 檢視器連到 `localhost:5901`：

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### 按了 Ctrl-C，ROS 2 指令還是不結束

在容器的另一個 Bash 視窗中，用 `ps -al` 列出程序，再用 `kill` 依 PID 結束卡住的 `ros2` 和 `python3` 程序（這裡是 334 和 272）：

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Windows 的 WSL2 安裝失敗

請依照 Microsoft 的 [WSL 安裝說明](https://learn.microsoft.com/en-us/windows/wsl/install)和 [WSL 疑難排解頁面](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)。最後的手段是在虛擬機器中執行 Ubuntu（附錄 A）；ROS 2 會變得遲緩。

### 重新啟動容器時，怎麼保留我的變更？

從映像檔建立的新容器，不會保留在舊容器內所做的變更。把執行中的容器的變更存成映像檔（commit 容器）；如果想備份到電腦以外的地方，可以推送到你自己的 Docker Hub 儲存庫：

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Jazzy 映像檔請用 `kaiaai/kaiaai:jazzy`。

!!! warning
    不要 commit 或公開含有機密資訊（例如你的 WiFi 帳密）的映像檔。


### 用一台電腦控制多台機器人

最簡單的做法：每台機器人一個 Docker 容器，各自有自己的 `--name` 和主機 UDP 連接埠。把每台機器人的 WiFi 設定指向它的連接埠：

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

如果要真正的主題命名空間，請以 Turtlebot3 的方式，編輯 `/ros_ws/src/makerspet_mini/config` 中的 YAML 檔（例如 [`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)）。使用 Jazzy 映像檔時，每個容器都有自己的網路，所以不需要 `--ipc=host`。

### 在 Raspberry Pi（ARM64）上執行 ROS 2 端

Docker 映像檔只支援 x86-64，所以在 Raspberry Pi 這類 ARM64 電路板上，請以原生方式安裝 ROS 2：

1. 在 Pi 上安裝 Ubuntu 22.04。
2. 用 [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh) 安裝 ROS 2 Iron（或依照官方的 ROS 2 Iron Ubuntu 安裝說明）。
3. 用 [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh) 安裝 Kaia.ai 附加套件。

如果是 ROS 2 Jazzy，請在 Ubuntu 24.04 上使用 [`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh) 和 [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh)。

!!! note
    套件的機器人上並沒有 Raspberry Pi；Pi 只是取代電腦。

## B.7 光達

依序檢查：光達有沒有旋轉、ESP32 有沒有收到它的資料、資料有沒有送到 ROS 2。

### 光達不轉

機器人連上執行 ROS 2 的電腦後，光達應該就會開始旋轉。如果沒有：

- 檢查光達的接線。
- 檢查你的型號是否在[支援的光達型號清單](https://github.com/kaiaai/kaiaai)上。
- 確認韌體和 ROS 2 都設定成你的型號（見下文）。兩者預設都是 LDROBOT LD14P。

### 檢查 ESP32 有沒有收到光達資料

光達旋轉時，觀察 Serial Monitor 的遙測資料。**LiDAR RPM 不能是零：**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` 代表 ESP32 收不到光達資料。檢查接線和型號設定。

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    外觀相似的型號不一定相容。有一位玩家用的是 LDROBOT LD14（不是 LD14P），結果看到 `LiDAR RPM 0.00`，RViz 中也沒有掃描；換成 LD14P 就解決了（[論壇 #62](https://github.com/makerspet/support/discussions/62)）。

### 檢查光達資料有沒有送到 ROS 2

啟動 RViz：

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

你應該會看到即時的光達點。如果沒有，請查看 ROS 2 終端機的輸出：

- 檢查印出的光達型號（`LDS model ...`）。如果不是你的型號，就是 ROS 2 端設定錯誤（見下文）。
- 找找 CRC 錯誤和「message(s) lost」訊息。WiFi 不穩會造成這些訊息（B.5），ROS 2 設定中的光達型號錯誤也會。

![印出了預期的光達型號；「message(s) lost」代表 WiFi 封包遺失。取自論壇 #25。](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### 使用 LD14P 以外的光達

要在**兩個**地方修改型號：

1. **韌體。**在 `config.yaml` 的 `lidar:` 區段中，把你的型號以外的每一行 `model:` 都註解掉，然後重新上傳 sketch 資料。開機時，Serial Monitor 應該會印出 `LIDAR model` 和你的型號。
2. **ROS 2。**在容器中，設定 `/ros_ws/src/makerspet_mini/config/telem.yaml` 裡的 `lidar_model`（例如 `3IROBOTIX-DELTA-2G`）。commit 容器以保留這項變更（B.6）。

（[論壇 #25](https://github.com/makerspet/support/discussions/25)。）接線指南（英文）：

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G 接到 BDC-30P 的光達連接埠。取自論壇 #25。](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![LDS02RR 接頭腳位。取自論壇 #45。](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Delta-2G 的 TX 輸出是 5 V，不是 3.3 V。你可以在 TX 上串聯一個電阻（100 Ω 到 10 kΩ）（[論壇 #25](https://github.com/makerspet/support/discussions/25)）。

### 更便宜的 LDS02RR 自製轉接板

如果官方 LDS02RR 轉接板的運費太貴，可以依照 [LDS02RR-ADPT-V030 電路圖](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf)接一塊 TB6612FNG 來驅動光達馬達。接頭位置可以在產品照片中看到（以及上面取自[論壇 #45](https://github.com/makerspet/support/discussions/45) 的腳位圖），所以不需要打開外殼。這塊轉接板的製造（CAM/CPL）檔案已不再提供。

### 光達 UART 要用 ESP32 的哪些腳位？（ESP32-S3、WROVER）

- **ESP32-S3：**硬體序列埠 1，GPIO17（TX）和 GPIO18（RX）。
- **ESP32-WROVER：**GPIO16 和 GPIO17 保留給 PSRAM。把光達的 TX/RX 改到 GPIO32/33。

如果光達在達到轉速前就關閉（馬達 RPM 錯誤），把 `scan_rpm_err_thresh` 調高，給它時間加速。

## B.8 建圖與導航

### 先整理好你的空間

- 擋住（例如用紙箱）光達偵測不到的物體：黑色（不反光）和透明的物體、低於雷射平面的物體、非常細的物體（例如稀疏的細網）、鏡子和高反光物體，以及被富含近紅外光的光源照射的物體（陽光、白熾燈泡）。
- 機器人無法越過厚地毯，或高於約 5 mm（1/5″）的門檻。
- 建圖時保持場景靜止；不要開關門。
- 清掉雜物，在障礙物之間留出充足的空間。
- 把斜坡擋起來。傾斜的地板會讓光達的雷射平面傾斜，把地圖弄亂。

### 「Goal Failed」錯誤

機器人找不到安全的路徑，通常是因為障礙物彼此太靠近。即使不會碰到，機器人也會拒絕離障礙物太近的路徑。

- 確認你有一張乾淨的地圖。
- 移除障礙物，並在其餘障礙物之間留出充足的空間。

![一張乾淨的地圖。](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

電腦太慢也會讓導航失敗。像 `Transform data too old when converting from odom to map` 這樣的錯誤，代表里程計處理花了太久時間。關閉吃資源的程式，或改用更快的電腦。

速度、膨脹半徑（機器人和障礙物保持的距離）和其他設定，都在容器中的 `/ros_ws/src/makerspet_mini/config/navigation.yaml`（[GitHub 上的檔案](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)）。調校方法可以搜尋「ROS2 Nav2 tuning」；如果你找到更好的數值，請在論壇上分享。

!!! note
    如果你改變了機器人的尺寸（自己的設計），請更新韌體的 `config.yaml`、URDF，可能還有 `navigation.yaml`（[論壇 #60](https://github.com/makerspet/support/discussions/60)）。

### 地圖歪斜或變形

建圖時慢慢開，直行和轉彎都要慢；動作太快會讓 SLAM 把地圖嚴重扭曲。先用 `ros2 launch kaiaai_bringup monitor_robot.launch.py` 檢查感測器，再用遙控駕駛建圖。從簡單的房間開始（中央只有一個障礙物）。

如果地圖是在機器人移動時才變形，也請檢查編碼器校正（下一項）。

### 地圖變形，或機器人開出地圖（編碼器校正）

實際的車輪速度可能和指令速度不符，通常是因為 `config.yaml` 中的編碼器 PPR（每轉脈衝數）設錯了。

1. 讀取即時數值：

        ros2 param get /pet motor.encoder.ppr

    其他有用的參數：`motor.left.encoder.now`、`motor.right.encoder.now`、`motor.left.rpm.now`、`motor.right.rpm.now`、`base.wheel.diameter` 和 `base.wheel.track`。

2. 數一下車輪轉一整圈的編碼器計數，再除以 4。韌體會把設定的 PPR 乘以 4 來計算正交訊號的邊緣，所以請輸入 1 倍的數值。
3. 設定正確的 PPR，以及馬達實際能達到的 Max RPM，然後重新上傳 sketch 資料。


### 機器人直行時，掃描或地圖往側邊滑動

如果機器人直行時，掃描或地圖跟著機器人滑動，但轉彎看起來正常（而且里程計已經校正過），代表光達的安裝方向相對於它的 URDF 座標系有旋轉。在 laser joint 的 `rpy` 中加上對應的偏航（yaw）偏移量；光達轉了 180 度安裝時，加上 3.14 rad。

### 導航時機器人移動太慢

導航速度是由 Nav2 控制器決定的，不是遙控。在 `navigation.yaml` 的 `controller_server` 區段，`FollowPath` 下：

- `max_vel_x`：最高前進速度，單位 m/s（預設 0.22），這是最主要的參數。逐步調高，例如到 0.30，並把 `max_speed_xy` 設成相同的數值。
- `max_vel_theta`：最高轉彎速度，單位 rad/s（預設 1.0）。
- `acc_lim_x` 和 `acc_lim_theta`：可以選擇調高，讓機器人更快達到目標速度。

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml) 列出的驅動系統上限是 `max_lin_vel: 0.4` m/s 和 `max_ang_vel: 7.72` rad/s（以 200 RPM 馬達計算，降額到 90%），所以讓 `max_vel_x` 保持在 0.4 以下，並留有餘裕。速度越快，路徑規劃器的反應時間越少，所以請小幅調高數值並測試。

修改後重新啟動導航的 launch 檔。要保留變更，請用你執行的映像檔標籤 commit 容器：

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### 機器人發出喀喀聲

如果零件是你自己 3D 列印的，列印滾輪時請在切片軟體中把 **Seam Position** 設為 **Random**，否則接縫可能讓它發出喀喀聲。車輪也照樣設定，否則機器人可能會輕微搖晃（附錄 D）。

## B.9 Serial Monitor 參考輸出

### 正常開機：已連上 WiFi 和執行 ROS 2 的電腦

正常運作的機器人重置後的輸出（省略了開機 ROM 的訊息）：

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
Board model BDC-30P, version v1.1.0, manufacturer makerspet.com
LIDAR model LDROBOT LD14P
LIDAR RX buffer size 1024, baud rate 230400
Battery ADC attenuation 7.00, voltage 0.99V
Motor driver type IN1_IN2; motor encoder type AB_QUAD
Motor Max RPM 180.00; encoder PPR 1035.00 TPR 4140.00

Connecting to WiFi NETGEAR48 ... connected, IP 192.168.1.5
Connecting to Micro-ROS agent 192.168.1.113 ... success
Syncing time ... OK
UTC time Tue Feb 11 23:02:53 2025
micro-ROS client key 0xDD9181CC; ROS2 node /pet
Micro-ROS initialized
LiDAR info Model: LDROBOT LD14P
startLIDAR() result: OK

Telem avg 106 max 5667ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

這是在 USB 供電、電池關閉的情況下擷取的，所以電壓約 1 V，光達 RPM 為零。開啟電池後，應該會看到你的電池電壓和不為零的光達 RPM（B.7）。

輸出停在哪裡，就告訴你該往哪裡找：

- 停在 `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`：WiFi 設定模式。連上 `KAIA.AI` 並完成設定（B.5）。
- 重複出現 `Connecting to WiFi ...`：請見「ESP32 連不上 WiFi」（B.5）。
- 重複出現 `Connecting to Micro-ROS agent ...`：請見「ESP32 連上了 WiFi，卻連不上執行 ROS 2 的電腦」（B.5）。

### 已上傳韌體，但沒有 sketch 資料

套件的 ESP32-E 會印出：

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

上傳 sketch 資料（第 3 章）。
