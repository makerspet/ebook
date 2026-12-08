# 1. 組裝機器人

影片（英文）：[How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

你要把馬達接到 BDC-30P 驅動板、組裝底盤、裝上 ESP32、電池和光達（LiDAR），再把 ESP32 接到你的電腦。這個階段還不需要任何軟體。熟悉步驟後，組裝大約一小時；第一次組裝請多預留一些時間。

![完成的機器人：ESP32、N20 馬達和光達。](yt:6GtjAB19GP8@0:05)

!!! note
    影片示範的是 2025 年 2 月的組裝說明。「影片錄製後的更新」方框補上了之後上電測試與疑難排解指南（[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)）中的修正。

## 套件內容與所需工具

開始之前，先把所有東西擺出來：

- **底板**（圓形，白色）。
- **電路板支柱**（4 根）和**光達支柱**（4 根）。
- **滾輪支架**（2 個）、**滾輪**及它的**金屬軸**。
- **馬達壓板**（2 片）和兩個**附編碼器的 N20 減速馬達**。
- **車輪**（2 個）和**輪胎**（2 個）。
- **馬達線**（2 條）：一端是插頭，另一端是散線。
- **BDC-30P 驅動板**（開源）。
- **Maker's Pet ESP32-E 30 針開發板**，與原版 30 針 ESP32 DOIT DevKit v1 相容。
- **LDROBOT LD14P 光達**和它的**轉接線**。
- **光達圍圈**（固定光達的白色圓環）。
- 可裝 6 顆 3 號（AA）電池的**電池盒**。
- 兩種 **M3 螺絲**：*平頭螺絲*用在底板的下方；其他地方都用*內六角圓頭螺絲*。

工具：

- 十字螺絲起子，用來鎖平頭螺絲和螺絲端子台（電動起子可有可無）。
- 六角扳手或六角起子頭，用來鎖內六角圓頭螺絲。
- 剝線鉗。
- 連接 ESP32 用的 USB 傳輸線。

![攤開的套件內容。](yt:6GtjAB19GP8@0:16)

!!! tip "自己列印零件"
    塑膠零件是開源的。附錄 D 列出了列印檔案，以及唯一需要注意的切片軟體設定。

## 把馬達線接到電路板

趁電路板還拿在手上時，先接好螺絲端子台。

1. 把電路板上所有的接線端子完全鬆開。

![把所有端子完全鬆開。](frames/open_up_all_terminals.jpg)

2. 把馬達線剝掉 8–10 mm 的絕緣皮。
3. 把裸露的銅絲往回折到絕緣皮上。末端變粗，夾得更牢。
4. 讓裸露的銅絲**朝上**插入導線，再鎖緊螺絲。

<div class="pair" markdown="1">
![插入導線，金屬部分朝上。](yt:6GtjAB19GP8@0:31)
![鎖緊端子螺絲。](frames/tighten_the_terminal_screw.jpg)
</div>

5. 用同樣方法接好其餘導線，每個馬達端子台接一條馬達線。輕拉每條導線，確認有夾牢。

<div class="keep" markdown="1">
兩個馬達端子台的順序相同：

| 端子 | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| 導線顏色 | 紅 | 白 | 藍 | 綠 | 黃 | 黑 |
</div>

!!! note
    這是目前出貨的線材顏色。補貨的線材顏色可能不同；如果不同，請以插頭上的針腳順序和電路板上的端子標示為準。

![兩條馬達線都接好了。](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    螺絲端子台沒鎖緊，是馬達「不會動」最常見的原因，通常是因為剝線的長度太短。如果不確定，就剝得比 8–10 mm 長一點（見[疑難排解](#troubleshooting-tips)）。

## 組裝底盤

### 支柱

1. 用**平頭 M3 螺絲**把四根**電路板支柱**（較短的支柱）鎖在底板上。按照圖中的方向擺放每根支柱的凸片：用手抓住支柱和凸片，小心地轉到定位。

<div class="pair" markdown="1">
![安裝電路板支柱。](frames/attach_board_posts_process.jpg)
![四根電路板支柱都裝好了。](frames/attach_board_posts_result.jpg)
</div>

2. 用同樣方法，按照圖中的方向裝上四根較長的**光達支柱**。

<div class="pair" markdown="1">
![安裝光達支柱。](frames/attach_lidar_posts_process.jpg)
![電路板支柱和光達支柱都按圖中方向裝好了。](frames/attach_lidar_posts_result.jpg)
</div>

### 萬向滾輪

1. 用**內六角圓頭 M3 螺絲**把兩個**滾輪支架**裝在底板後方，先不要鎖太緊。

<div class="pair" markdown="1">
![安裝滾輪支架。](frames/attach_caster_mounts_process.jpg)
![滾輪支架裝好了。](frames/attach_caster_mounts_result.jpg)
</div>

2. 把金屬軸穿過滾輪。
3. 把軸的兩端放進兩個滾輪支架。
4. 鎖緊滾輪支架的螺絲。
5. 把滾輪壓在桌面上，前後推動底板，直到滾輪能自由轉動。

<div class="pair" markdown="1">
![把軸穿過滾輪。](frames/insert_roller_shaft_process.jpg)
![把軸的兩端放進滾輪支架。](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![滾輪裝好了，底部視圖。](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![鎖緊滾輪支架的螺絲。](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![推動底板，讓滾輪轉順。](frames/loosen_the_roller_process.jpg)
![支柱和滾輪都裝好了，頂部視圖。](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### 馬達

1. 把每個馬達放進它的壓板，正面與壓板齊平。
2. 用**三顆平頭 M3 螺絲**把每個馬達鎖在底板上，馬達軸朝外。
3. 不要鎖太緊，否則可能把塑膠底板壓彎。

<div class="pair" markdown="1">
![把馬達放進馬達壓板。](yt:6GtjAB19GP8@1:42)
![把馬達鎖在底板上，不要鎖太緊。](yt:6GtjAB19GP8@2:05)
</div>

![兩個馬達都裝好了，馬達軸朝外。](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "影片錄製後的更新"
    確認沒有任何電路板支柱的凸片碰到馬達。支柱壓到馬達可能讓它卡住，而卡住的馬達通電後可能燒毀。如果碰到了，轉動支柱，讓凸片轉開。

![確認電路板支柱的凸片沒有碰到馬達。](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "影片錄製後的更新"
    塑膠零件（包括底板）一旦變形，可能摩擦到馬達齒輪或編碼器圓盤，讓馬達卡死並燒毀。馬達螺絲鎖到剛好緊就好。

### 車輪

1. 確認每個車輪上沒有碎屑。
2. 把輪胎整圈壓進車輪的溝槽。

<div class="pair" markdown="1">
![把輪胎套上車輪。](frames/attach_tire_process.jpg)
![用手指把輪胎壓進溝槽。](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. 找出馬達軸上的平面，以及車輪軸孔裡對應的平面。

<div class="pair" markdown="1">
![馬達軸上的平面。](frames/motor_shaft_flat_being_pointed_out.jpg)
![車輪軸孔裡的平面。](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. 對齊兩個平面，用雙手把車輪完全壓進馬達軸。
5. 用手轉動每個車輪，確認沒有摩擦。

![用雙手把車輪完全壓進馬達軸。檢查車輪轉動。](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "影片錄製後的更新"
    齒輪箱裡的沙粒或塑膠屑可能卡住齒輪，燒毀馬達。所以要先清潔車輪和軸孔。

## 安裝電路板

1. 把每條馬達線的插頭對準馬達背面的接頭，輕輕壓進去。如果插不進去，請檢查是否對齊，不要硬插。

<div class="pair" markdown="1">
![把插頭對準馬達的插座。](frames/align_plug_with_the_motors_receptacle.jpg)
![輕輕壓進插頭。](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. 把線材從電路板下方繞過，並在馬達插頭處把導線輕輕往下彎。

![把線材從電路板下方繞過。在馬達插頭處把導線輕輕往下彎。](yt:6GtjAB19GP8@2:50)

3. 用**四顆內六角圓頭 M3 螺絲**把電路板鎖在支柱上。

![把電路板鎖在支柱上。](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    插上每條線之前，先檢查馬達的接頭：它的塑膠外殼可能會從針腳上滑出來。見[疑難排解](#troubleshooting-tips)。

## 接上電池

1. 把電池盒的導線接到 `+BAT`、`GND`、`ExtVmot` 螺絲端子台：紅線接 `+BAT`，黑線接 `GND`。
2. 開啟電源**之前**先檢查極性。極性接反會燒毀電路板。
3. 這次**不要**把剝好的銅絲往回折，直接插進去。

![電池線接在螺絲端子台上：紅線接 +BAT，黑線接 GND。](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## 插上 ESP32 開發板

把 **Maker's Pet ESP32-E 30 針開發板**插進電路板的插座，USB 接頭朝向**電池螺絲端子台**。完全壓下去之前先檢查方向：插反的話，電源會接到錯誤的針腳上。

![插上 ESP32 開發板。檢查方向。](frames/check_the_module_orientation.jpg)

!!! note
    我用 Maker's Pet ESP32-E 測試和支援這個套件，它與原版 30 針 ESP32 DOIT DevKit v1 相容。其他廠商的仿製板也許能用，但不在支援範圍內。

## 準備光達

1. 用**三顆內六角圓頭 M3 螺絲**把**光達圍圈**裝到光達上，不要留縫隙。

<div class="pair" markdown="1">
![安裝光達圍圈。](frames/attach_lidar_skirt.jpg)
![圍圈和光達之間沒有縫隙。](yt:6GtjAB19GP8@3:40.5)
</div>

## 電池

1. 確認電路板的電源開關在 **OFF**（關）的位置。
2. 把 6 顆 3 號電池裝進電池盒，按照圖中的位置放在底板上。

<div class="pair" markdown="1">
![確認電源開關在 OFF。](frames/make_sure_power_switch_is_off.jpg)
![放上電池盒。](frames/place_the_battery.jpg)
</div>

!!! update "影片錄製後的更新：改裝 18650 充電電池座"
    BDC-30P 是為**不可充電的鹼性**電池（6 顆 3 號電池）設計的，對充電電池沒有任何保護，而充電電池使用不當可能有危險。**使用充電電池須自行承擔風險。**

    如果你還是要用 2 節的 18650 電池座（它放得進 120 mm 底板）：

    - 只用**有保護板**的電池（具備短路、過電流、過充和過放保護），並以**串聯**方式連接。
    - 把電池從電池座取出，用你自己的充電器充電。
    - 選擇額定約 3 A 連續、5 A 峰值電流的電池。
    - 把後方支柱裝在底板的**外側備用孔**。
    - 用兩顆 M3 平頭螺絲，把電池座擋塊裝在電池後方的兩個備用孔上。
    - 使用與新的後方支柱位置相符的**加寬光達圍圈**。

![18650 電池座改裝。](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## 連接光達

1. 把光達轉接線的導線接到電路板的 `LIDAR` 排針：

    | 排針腳位 | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | 導線顏色 | 黑 | 黃 | 紅 | 綠 |

    補貨的線材可能是其他顏色；請以針腳標示為準。

![把光達的導線接到電路板。](frames/connect_lidar_wires.jpg)

2. 把插頭對準光達的接頭，輕輕推入，直到「喀」一聲卡住。
3. 把導線整齊地折好，再把光達放到機器人上。

<div class="pair" markdown="1">
![對準插頭，輕輕推入直到卡住。](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![折好導線，放上光達。](frames/fold_wires_and_place_lidar.jpg)
</div>

上傳韌體之前，先不要把光達固定。


## 連接電腦

小心地把光達放到桌上一旁（仍然接著電路板），這樣才碰得到 ESP32-E 的 USB 接頭。用 USB 傳輸線把 ESP32 接到電腦。機器人已經準備好上傳韌體了。

![準備上傳韌體！](yt:6GtjAB19GP8@4:32)

!!! tip
    如果電腦偵測不到 ESP32，換一條 USB 傳輸線試試。有些線只能充電。

## 疑難排解訣竅 {: #troubleshooting-tips }

**螺絲端子台接觸不良。**通常是剝線的長度太短。剝得比影片中更長一些。

![導線剝得比圖中更長一些。](frames/even_longer_than_shown.jpg)

**螺絲在塑膠裡鎖不緊。**鎖太緊把螺紋弄壞了。把一小根木籤塞進孔裡，再把螺絲鎖回去。

![塞入木籤來修補螺紋。](frames/insert_a_splinter_to_fix_thread.jpg)

**馬達接頭的外殼滑上來了。**塑膠外殼可能往上滑，脫離接頭的針腳。插線之前，先把它完全壓回去。

![接頭外殼完全滑上來了；把它壓回去。](frames/slide_connector_housing_up_fully.jpg)

**一個馬達會動，另一個不會。**把兩個馬達的接線對調。如果問題跟著換到另一側，就是馬達（或它的線）有問題；如果問題留在原來那側，就檢查那一側的螺絲端子台。

![對調兩個馬達的接線。](frames/swap_two_motors_connections.jpg)

**檢查綠色的編碼器指示燈。**接上電池後，每個馬達的編碼器板都應該亮綠燈。如果有一個沒亮，表示那個編碼器沒有供電：檢查電池、開關，以及馬達到線材、線材到電路板的連接。

![檢查馬達編碼器的指示燈。](frames/check_motor_encoder_lights.jpg)

!!! update "影片錄製後的更新：指南中的更多馬達檢查"
    - 沒有任何**電路板支柱的凸片碰到馬達**（見「馬達」一節）。
    - **電源開關在 ON**，電池已接上且電量充足。ESP32 的電源 LED 應該會亮。
    - 馬達線接在**正確的螺絲端子台**上，沒有斷線或鬆脫。
    - **齒輪箱裡沒有碎屑**；碎屑可能卡死齒輪，燒毀馬達。
    - **馬達螺絲沒有鎖太緊**；變形的塑膠可能卡到齒輪或編碼器圓盤。
    - 輕輕轉動磁鐵，帶動馬達的核心軸。它應該能自由轉動；如果轉不動，馬達或它的齒輪箱可能卡住了。
    - 編碼器感測器可能被壓彎而碰到編碼器輪。小心地把它扳回去，並確認編碼器磁鐵能自由轉動。
    - 沒有線材摩擦到馬達的編碼器磁鐵。

    需要韌體和 ROS2 執行時才能做的檢查（例如馬達只會全速轉，或只往一個方向轉），請見上電測試那一章。

!!! update "影片錄製後的更新：接上電池卻沒有電"
    - 檢查電路板的 ON/OFF 開關。
    - 檢查電池線是否接在正確的端子上且接觸良好；在電路板的電源端子上量測電壓。
    - 檢查**極性**。極性接反會燒毀電路板。
    - 檢查電池在電池盒裡接觸良好（太緊的就搖一搖），並逐一量測每顆電池。

接下來，安裝軟體並上傳韌體。

![完成的機器人。祝你製作愉快！](frames/the_finished_robot.jpg)
