# 3. Firmware'i yükleyin ve robotu ilk kez çalıştırın

Video (İngilizce): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Firmware'i ve yapılandırmasını ("sketch verileri") ESP32'ye yükleyecek, robotu WiFi ağınıza
bağlayacak ve PC'nizde ROS2 yazılımını başlatacaksınız. Sonunda tekerlekleri klavyenizden
sürecek ve canlı LiDAR verilerini göreceksiniz.

Monte edilmiş robota (Bölüm 1) ve Bölüm 2'deki PC yazılımına ihtiyacınız var. Yaklaşık
30 dakika ayırın.

## Firmware'i yükleyin

Bu adımlar Arduino IDE 2.x'i kullanır. IDE 1.8.19 kullanıyorsanız aşağıdaki
[Arduino IDE 1.8.19 kullanıyorsanız](#ide1-upload) kısmına bakın; yalnızca menüler farklıdır.

1. `kaiaai-esp32` sketch'ini açın. IDE kütüphane veya kart güncellemeleri önerirse **LATER**'a tıklayın.

   ![Güncelleme pencerelerini kapatın. Güncellemeyin.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Karttaki açma/kapama anahtarı **kapalıyken** ESP32'yi USB ile PC'nize bağlayın.

   ![USB kablosunu ESP32'ye takın.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Kart seçicide **DOIT ESP32 DEVKIT V1**'i ve COM portunuzu (videoda `COM3`) seçin.

   ![Kartı ve COM portunu seçin.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. **Upload**'a (sağ ok) tıklayın. İlk derleme biraz sürer.
5. Çıktıda `Connecting....` göründüğünde, ESP32'yi indirme moduna almak için **BOOT**'a 3 ila 5
   saniye basılı tutun.

   <div class="pair" markdown="1">
   ![Yükleme bağlanmaya başlıyor…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…şimdi BOOT'a 3–5 saniye basın.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Video çekildiğinden beri"
    Bazı ESP32 kartlarında BOOT'a basmak gerekmez; yükleme onsuz başarılı oluyorsa sorun yok.
    `Failed to connect to ESP32: No serial data received` ile başarısız olursa tekrar deneyin ve
    `Connecting...` görünür görünmez BOOT'a basın.

6. Yüklemenin başarılı olduğunu doğrulayın: çıktı `Hash of data verified.` ve
   `Hard resetting via RTS pin...` ile biter.

   ![Firmware başarıyla yüklendi.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. **Tools → Serial Monitor**'ü (seri monitör) **115200 baud**'da açın ve ESP32'nin **EN** (reset)
   düğmesine basın.

   ![ESP32'nin reset (EN) düğmesine basın.](frames/press_esp32_reset.jpg)

8. ESP32 açılır ve beklendiği gibi sketch verilerini ister:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 sketch verilerini istiyor.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Sketch verilerini yükleyin

Sketch verileri, robotun yapılandırma dosyası `config.yaml` ile WiFi kurulum web sayfasından
oluşur. Ayrı bir flash alanında (SPIFFS) durduğu için ayrıca yüklenir.

1. **Serial Monitor'ü kapatın**; COM portunu tutar ve yükleme başarısız olur.
2. **Sketch → Show Sketch Folder**'ı açın ve `data` klasörüne girin. Bu klasörde firmware'in
   açılışta yüklediği `config.yaml`, diğer donanımlar için yapılandırma dosyaları, `favicon.png` ve
   `index.html` bulunur.

   ![data klasörü.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. BDC-30P kartlı BLD-120MM-PACK'in yapılandırması olan `config_mini_bdc_30p.yaml` **dışındaki** tüm
   `.yaml` dosyalarını silin. `favicon.png` ve `index.html` kalsın.
4. `config_mini_bdc_30p.yaml`'ın adını `config.yaml` olarak değiştirin. Bu dosya ESP32 pinlerini, motorları ve LiDAR modelini ayarlar.

   <div class="pair" markdown="1">
   ![Yalnızca BDC-30P yapılandırmasını bırakın…](yt:tKfVU1n5TjA@1:44)
   ![…ve adını config.yaml yapın.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Kod penceresinin içine tıklayın, **Ctrl+Shift+P**'ye basın, `Upload` yazın ve
   **Upload SPIFFS to Pico/ESP8266/ESP32**'ye tıklayın. `Connecting....` göründüğünde **BOOT**'u 3 ila 5 saniye basılı tutun.

   ![Upload SPIFFS to Pico/ESP8266/ESP32'yi seçin.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Yüklemenin başarılı olduğunu doğrulayın: IDE **SPIFFS upload completed!** gösterir.

   ![Sketch verileri yüklendi.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Hemen `ERROR: No port specified, check IDE menus.` ile başarısız olursa IDE'yi yeniden başlatıp
   tekrar deneyin. Bu sık olur.

   ![Sık görülen bir SPIFFS yükleme hatası.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Sketch verilerini yükleme hâlâ başarısız olursa"
    - `Could not open COM3, the port doesn't exist`: Serial Monitor'ü kapatın, USB kablosunu
      kontrol edin, tekrar deneyin.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: `data` içindeki bir dosya adı
      30 karakterden uzun.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: IDE'de yanlış kart seçili.

    Daha fazlası için Ek B'ye bakın.

7. SPIFFS Upload çıktı sekmesini kapatın, Serial Monitor'ü yeniden açın ve **EN**'ye basın. ESP32
   `config.yaml`'ı yükler ve WiFi yapılandırma moduna girer:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Yapılandırma yüklendi; WiFi yapılandırmasına hazır.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Arduino IDE 1.8.19 kullanıyorsanız {: #ide1-upload }

IDE 2.x kullanıyorsanız bu kısmı atlayın. IDE 1.8.19'da yukarıdaki iki kısım yerine bu adımları
izleyin.

### Firmware'i yükleyin

1. `kaiaai-esp32` sketch'ini açın. IDE kütüphane veya kart güncellemeleri önerirse reddedin.
2. Karttaki açma/kapama anahtarı **kapalıyken** ESP32'yi USB ile PC'nize bağlayın.

   ![USB kablosunu ESP32'ye takın.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module**'ü seçin.

   ![ESP32 Dev Module'ü seçin.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. **Tools → Port** altında COM portunuzu seçin.
5. **Upload**'a (sağ ok) tıklayın. İlk derleme biraz sürer.
6. Çıktıda `Connecting....` göründüğünde **BOOT**'u 3 ila 5 saniye basılı tutun.

   ![Şimdi BOOT'a 3–5 saniye basın.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Video çekildiğinden beri"
    Bazı ESP32 kartlarında BOOT'a basmak gerekmez; yükleme onsuz başarılı oluyorsa sorun yok.
    `Failed to connect to ESP32: No serial data received` ile başarısız olursa tekrar deneyin ve
    `Connecting...` görünür görünmez BOOT'a basın.

7. Yüklemenin bitmesini bekleyin ve başarılı olduğunu doğrulayın: çıktı
   `Hash of data verified.` ve `Hard resetting via RTS pin...` ile biter.

   ![IDE 1.8.19'da firmware yükleniyor.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. **Tools → Serial Monitor**'ü açın ve baud hızını **115200** yapın.
9. ESP32'nin **EN** (reset) düğmesine basın.

   ![ESP32'nin reset (EN) düğmesine basın.](frames/press_esp32_reset.jpg)

10. ESP32'nin yeni firmware ile açıldığını ve sketch verilerini istediğini doğrulayın:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 yeni firmware ile açılıyor.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Sketch verilerini yükleyin

1. **Serial Monitor'ü kapatın.** Açıkken COM portunu tutar ve sketch verilerinin yüklenmesi
   başarısız olur.
2. **Sketch → Show Sketch Folder**'ı açın ve `data` klasörüne girin.
3. `config_mini_bdc_30p.yaml` **dışındaki** tüm `.yaml` dosyalarını silin. `favicon.png` ve
   `index.html` kalsın.
4. `config_mini_bdc_30p.yaml`'ın adını `config.yaml` olarak değiştirin.

   ![Adını config.yaml yapın.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. **Tools → ESP32 Sketch Data Upload**'u çalıştırın.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Çıktıda `Connecting....` göründüğünde **BOOT**'u 3 ila 5 saniye basılı tutun.

   <div class="pair" markdown="1">
   ![Çıktıda Connecting… görünüyor.](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…şimdi BOOT'a 3–5 saniye basın.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Yüklemenin başarılı olduğunu doğrulayın: durum çubuğu **SPIFFS Image Uploaded** gösterir ve
   çıktı `Hash of data verified.` ve `Hard resetting via RTS pin...` ile biter.

   ![Sketch verileri başarıyla yüklendi.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Sketch verilerini yükleme başarısız olursa"
    - `Could not open COM3, the port doesn't exist`: Serial Monitor'ü kapatın, USB kablosunu
      kontrol edin, tekrar deneyin.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: `data` içindeki bir dosya adı
      30 karakterden uzun.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: IDE'de yanlış kart seçili.

    Daha fazlası için Ek B'ye bakın.

8. **Tools → Serial Monitor**'ü yeniden açın.
9. ESP32'nin **EN** (reset) düğmesine basın.
10. ESP32'nin `config.yaml`'ı yüklediğini ve WiFi yapılandırma moduna girdiğini doğrulayın:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 açılıyor ve config.yaml'ı yüklüyor.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Robotun WiFi ayarlarını yapın

Yapılandırma (AP) modunda ESP32 kendi erişim noktasını, `KAIA.AI`'ı oluşturur. Ona bağlanın ve
bir web sayfasından robota WiFi adınızı, şifrenizi ve ROS2 yazılımının çalıştığı PC'nizin IP
adresini girin.

1. AP modunda ESP32'nin mavi etkinlik LED'i **sürekli yanar**.

   ![Etkinlik LED'i sürekli yanıyor: AP modu.](yt:tKfVU1n5TjA@4:04)

   | Etkinlik LED'i | Robot ne yapıyor |
   |---|---|
   | Sürekli yanıyor | AP modu, WiFi yapılandırmasını bekliyor |
   | Yavaş yanıp sönüyor, saniyede bir | WiFi ağınıza bağlanıyor |
   | Çok yavaş yanıp sönüyor, 20 saniyede bir | WiFi'a bağlı, ROS2 PC'sine bağlanıyor |
   | Hızlı yanıp sönüyor | ROS2 PC'sine bağlı |

2. PC'nizde, PowerShell'de veya `cmd.exe`'de şunu çalıştırın:

    ```
    ipconfig
    ```

3. VMware veya başka bir sanal bağdaştırıcının değil, **Wireless LAN adapter Wi-Fi** altındaki
   **IPv4 Address** değerini not edin (videoda `192.168.1.113`).

   ![Wi-Fi bağdaştırıcısının IPv4 Address değerini not edin.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. PC'nizi açık **KAIA.AI** ağına bağlayın.

   ![KAIA.AI'a bağlanın.](yt:tKfVU1n5TjA@4:34)

5. **Kaia.ai Robot Configurator**'ı açmak için tarayıcıda `http://192.168.4.1` adresine gidin.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. WiFi adınızı **SSID 2.4GHz** alanına, şifresini **WiFi Password** alanına girin.
7. 3. adımdaki PC IPv4 adresinizi **Local PC IPv4** alanına girin ve **Connect**'e tıklayın.

   ![WiFi ve PC IP'sini doldurun, ardından Connect'e tıklayın.](yt:tKfVU1n5TjA@5:06)

!!! warning "Yalnızca 2.4 GHz WiFi"
    ESP32, 5 GHz kullanamaz. Router'ınızda ayrı ağ adları varsa 2.4 GHz olanı girin (videoda
    `NETGEAR48_5G` değil, `NETGEAR48`).

8. Sayfa, kaydedilen ayarlarla **Connecting to WiFi...** gösterir (`dest_port 8888`, robotun
   PC'nize ulaşmak için kullandığı porttur). Robot ayarları `/network.yaml`'a kaydeder, yeniden
   başlar ve WiFi ağınıza katılır:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Robot yeniden başladı ve WiFi ağınıza katıldı.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Devam etmeden önce PC'nizin WiFi ağınıza yeniden bağlandığından emin olun.

!!! note "PC'nizin IP adresi değişirse"
    Örneğin router yeniden başladıktan sonra robot WiFi'a katılır ama PC'yi bulamaz. Robotun WiFi
    ayarlarını sıfırlayın (bu bölümün sonunda) ve yeni adresi girin.

## PC'nizde robot yazılımını başlatın

1. Docker Desktop'ın çalıştığından emin olun.

   ![Docker Desktop çalışıyor olmalı.](yt:tKfVU1n5TjA@5:30)

2. X sunucunuzun çalıştığından emin olun; robot yazılımının pencerelerini (RViz) masaüstünüzde o
   gösterir. Videoda XLaunch ile başlatılan VcXsrv kullanılıyor: **Display number**'ı `0` yapın,
   ardından **Finish**'e kadar **Next**'e tıklayın.

   ![XLaunch'ta Display number'ı 0 yapın.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Windows PowerShell'i açın ve robot yazılımı konteynerini başlatın:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron konteynerini başlatın.](yt:tKfVU1n5TjA@5:54)

   Komut istemi `root@6028bbee19de:/ros_ws#` gibi bir şeye dönüşür: konteynerin içinde bir Linux
   terminali. Robot PC ile 8888/udp portu üzerinden konuşur; `dest_port 8888` bu yüzdendir.

!!! tip "docker run başarısız olursa"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: Docker Desktop'ı başlatın.
    - `Conflict. The container name "/makerspet" is already in use`: önceki oturumunuzun konteyneri
      hâlâ çalışıyor. `docker container stop makerspet` çalıştırın ve tekrar deneyin. Bir dahaki
      sefere her terminalden pencereyi kapatarak değil, `exit` ile çıkın.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: PC'nizi yeniden başlatın.

## Robotu ilk kez çalıştırın ve motorları test edin

1. Robotun mesajlarını izlemek için Arduino Serial Monitor'ü açın.
2. Tekerlekler serbestçe dönebilsin diye robotu küçük bir kutu gibi bir yükseltinin üzerine koyun.

   ![Tekerlekler havada.](yt:tKfVU1n5TjA@6:10)

3. Açma/kapama anahtarını **açın** ve **EN**'ye basın. Robot WiFi ağınıza katılır ve PC'nize
   ulaşmaya çalışır (`Connecting to Micro-ROS agent 192.168.1.113 ...`). WiFi bağlantısı başarısız
   olursa **EN**'ye tekrar basın.
4. Konteyner terminalinde şunu çalıştırın:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Fiziksel robot launch dosyasını çalıştırın.](yt:tKfVU1n5TjA@6:26)

5. Robot bağlanır ve Serial Monitor düzenli olarak durum yazdırır:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Robot, Serial Monitor'de durumunu bildiriyor.](frames/telem_robot_status.jpg)

6. Etkinlik LED'i artık hızlı yanıp söner.

!!! tip "Durum satırını okuyun"
    `Telem`; LiDAR hızını, tekerlek hızlarını, pil gerilimini ve WiFi sinyalini (RSSI) gösterir.
    **LiDAR RPM sıfır olmamalı.** `0.00`'da kalıyorsa LiDAR tellerini ve `config.yaml`'ın
    LiDAR'ınıza (varsayılan olarak LD14P) uyduğunu kontrol edin.

!!! update "Video çekildiğinden beri: antivirüs"
    Antivirüs yazılımı robotun PC'nize bağlanmasını engelleyebilir. Benim Avast'ım Aralık 2025'te
    bu portları engellemeye başladı. Robot WiFi'a katılıyor ama PC'ye hiç bağlanmıyorsa
    antivirüsünüzü devre dışı bırakmayı deneyin.

!!! tip "WiFi'a bağlı ama PC'ye değil mi?"
    `Connecting to Micro-ROS agent ...` satırı `success` olmadan tekrarlanıyorsa:

    - Konteynerde `physical.launch.py`'nin çalıştığını kontrol edin.
    - Robotun ve PC'nin aynı ağda olduğunu ve ağın cihazların birbiriyle konuşmasını engellemediğini
      ("client isolation", istemci yalıtımı) kontrol edin; kafe, restoran ve üniversite ağları
      bunu sıkça yapar.
    - PC'nizin IP adresinin değişmediğini kontrol edin.
    - PC'nizin gelen yerel bağlantıları kabul ettiğinden ve antivirüsünüzün bunları engellemediğinden
      emin olun (yukarıdaki kutuya bakın).

    Daha fazlası için Ek B'ye bakın.

7. Windows Terminal'de pencereyi yatay olarak bölüp ikinci bir PowerShell paneli açmak için
   **Alt+Shift+-**'ye basın.
8. Panelin içine tıklayın ve çalışan konteynerde başka bir terminal açın:

    ```
    docker exec -it makerspet bash
    ```

9. Teleoperasyon uygulamasını çalıştırın:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Konteynerdeki ikinci terminal teleop_keyboard'u çalıştırıyor.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "İleri düzey: komut geçmişi"
    Bir konteyner terminalinde sık kullanılan robot komutları arasında gezinmek için **yukarı** ve
    **aşağı** ok tuşlarına basın. Bu komutlar, Docker imajı oluşturulurken bash geçmişine önceden
    yüklendi.

10. Teleop paneli seçiliyken tekerlekleri sürün:
    - İleri yönde maksimum hıza çıkmak için **w**'ye art arda basın. Serial Monitor'de tekerlek
      RPM'inin arttığını izleyin.
    - Yavaşlayıp geri gitmek için **x**'e birkaç kez basın.
    - Durmak için **space**'e (boşluk), ardından sağa dönmek için **d**'ye basın.
    - Durmak için **space**'e, ardından sola dönmek için **a**'ya basın.
    - Durmak için **space**'e basın.

    ![Tekerlekler maksimum hızda.](yt:tKfVU1n5TjA@7:12)

İki tekerlek de doğru yönde dönüyorsa motorlar çalışıyor. Bir tekerlek dönmüyor, ters dönüyor veya
yalnızca tam hızda çalışıyorsa Ek B'ye bakın.

## LiDAR'ı kontrol edin

1. Gücü kapatın ve USB kablosunu çıkarın.
2. LiDAR'ı **alyan bombe başlı M3 vidalarla** LiDAR direklerine yeniden takın.

   ![LiDAR'ı yeniden takın.](yt:tKfVU1n5TjA@7:48)

3. Bir PowerShell panelinin içine tıklayın ve bölmek için **Alt+Shift+-**'ye basın. Panel yanlış
   yerde açılırsa içine `exit` yazın ve tekrar deneyin.
4. Başka bir konteyner terminali açın ve LiDAR görselleştirmesini başlatın:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Üçüncü terminal RViz'i açıyor.](yt:tKfVU1n5TjA@8:14)

   Boş bir RViz penceresi açılır.

5. Robotu açın. RViz'deki beyaz noktalar LiDAR'ın gördükleridir; kırmızı ok robotun hangi yöne
   baktığını gösterir.

   ![RViz'de canlı LiDAR taraması.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz açılmıyor mu?"
    `could not connect to display host.docker.internal:0.0`, X sunucunuzun çalışmadığı anlamına
    gelir. Başlatın (display number 0) ve komutu yeniden çalıştırın.

!!! note
    WiFi üzerinden ara sıra görülen `message(s) lost` ve `RESULT_CRC_ERROR` satırları normaldir.
    Bunları seyrek tutmak için robota güçlü bir WiFi sinyali sağlayın ve robot çalışırken ağı sakin
    tutun: örneğin aynı WiFi'daki başka bir PC'de veya telefonda video izlemeyin.

## Kapatma

1. Robotu kapatın.
2. Her terminalde **Ctrl+C**'ye basın.
3. Her terminale `exit` yazın. `docker run` terminalinden çıkmak konteyneri durdurur, `--rm` de
   onu siler; böylece ad bir dahaki sefere boştur.

Sırada evinizin haritasını çıkarmak ve robotun engellerin etrafından kendi başına gitmesini
sağlamak var.

## Robotun WiFi ayarlarını sıfırlayın

WiFi ağını veya PC'nizin IP adresini değiştirmek için:

1. ESP32'ye güç verin (USB veya pil).
2. **EN**'ye basın, ardından 1 saniye içinde **BOOT**'u basılı tutun. LED çok hızlı yanıp söner.
3. LED sürekli yanana kadar basılı tutmaya devam edin.
4. **BOOT**'u bırakın. ESP32 AP modunda yeniden başlar; WiFi'ı yukarıdaki gibi yeniden yapılandırın.

<div class="pair" markdown="1">
![EN'ye basın, ardından BOOT'u basılı tutun.](yt:tKfVU1n5TjA@9:16)
![BOOT'u bırakın: WiFi yapılandırma modu.](yt:tKfVU1n5TjA@9:24)
</div>

Tüm belgeler ve sorun giderme:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) ve Ek B.
