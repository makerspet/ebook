# 3. फ़र्मवेयर अपलोड करें और रोबोट को चालू करें

वीडियो (अंग्रेज़ी में): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

आप फ़र्मवेयर और उसका कॉन्फ़िगरेशन ("स्केच डेटा") ESP32 पर अपलोड करेंगे, रोबोट को अपनी WiFi से
जोड़ेंगे और अपने PC पर ROS2 सॉफ़्टवेयर शुरू करेंगे। अंत में आप कीबोर्ड से पहिये चलाएँगे और लाइव
LiDAR डेटा देखेंगे।

आपको असेंबल किया हुआ रोबोट (अध्याय 1) और अध्याय 2 का PC सॉफ़्टवेयर चाहिए। लगभग 30 मिनट रखें।

## फ़र्मवेयर अपलोड करें

ये स्टेप्स Arduino IDE 2.x के लिए हैं। IDE 1.8.19 के लिए नीचे
[अगर आप Arduino IDE 1.8.19 इस्तेमाल करते हैं](#ide1-upload) देखें; सिर्फ़ मेन्यू अलग हैं।

1. `kaiaai-esp32` स्केच खोलें। अगर IDE लाइब्रेरी या बोर्ड अपडेट का सुझाव दे, तो **LATER** पर क्लिक करें।

   ![अपडेट वाले पॉप-अप बंद करें। अपडेट न करें।](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. ESP32 को USB से अपने PC से जोड़ें, बोर्ड का पावर स्विच **off** रहे।

   ![USB केबल ESP32 में लगाएँ।](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. बोर्ड सिलेक्टर में **DOIT ESP32 DEVKIT V1** और अपना COM पोर्ट चुनें (वीडियो में `COM3`)।

   ![बोर्ड और COM पोर्ट चुनें।](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. **Upload** (दाईं ओर का तीर) पर क्लिक करें। पहली बार कंपाइल होने में समय लगता है।
5. जब आउटपुट में `Connecting....` दिखे, तो ESP32 को डाउनलोड मोड में लाने के लिए **BOOT** को 3 से 5
   सेकंड तक दबाकर रखें।

   <div class="pair" markdown="1">
   ![अपलोड कनेक्ट होना शुरू करता है…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…अब BOOT को 3–5 सेकंड दबाएँ।](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "वीडियो रिकॉर्ड होने के बाद से"
    कुछ ESP32 बोर्डों में BOOT दबाने की ज़रूरत नहीं होती; अगर इसके बिना अपलोड सफल हो जाए, तो ठीक है। अगर
    यह `Failed to connect to ESP32: No serial data received` के साथ फ़ेल हो, तो फिर से कोशिश करें और
    `Connecting...` दिखते ही BOOT दबाएँ।

6. पक्का करें कि अपलोड सफल हुआ: आउटपुट `Hash of data verified.` और
   `Hard resetting via RTS pin...` पर खत्म होता है।

   ![फ़र्मवेयर अपलोड सफल।](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. **Tools → Serial Monitor** को **115200 baud** पर खोलें और ESP32 का **EN** (रीसेट) बटन दबाएँ।

   ![ESP32 का रीसेट (EN) बटन दबाएँ।](frames/press_esp32_reset.jpg)

8. ESP32 बूट होता है और, जैसा अपेक्षित है, स्केच डेटा माँगता है:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 स्केच डेटा माँगता है।](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## स्केच डेटा अपलोड करें

स्केच डेटा रोबोट की कॉन्फ़िगरेशन फ़ाइल `config.yaml` और WiFi सेटअप वाला वेब पेज है। यह एक अलग
फ़्लैश एरिया (SPIFFS) में रहता है, इसलिए इसे अलग से अपलोड किया जाता है।

1. **Serial Monitor बंद करें**; वह COM पोर्ट को पकड़े रखता है और अपलोड फ़ेल हो जाएगा।
2. **Sketch → Show Sketch Folder** खोलें और `data` फ़ोल्डर में जाएँ। इसमें `config.yaml` है, जिसे
   फ़र्मवेयर पावर-अप पर लोड करता है, साथ ही दूसरे हार्डवेयर की कॉन्फ़िग फ़ाइलें, `favicon.png` और
   `index.html`।

   ![data फ़ोल्डर।](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. `config_mini_bdc_30p.yaml` को **छोड़कर** हर `.yaml` फ़ाइल डिलीट करें; यह BDC-30P बोर्ड वाले
   BLD-120MM-PACK की कॉन्फ़िग है। `favicon.png` और `index.html` रहने दें।
4. `config_mini_bdc_30p.yaml` का नाम बदलकर `config.yaml` करें। यह ESP32 के पिन, मोटरें और LiDAR मॉडल सेट करती है।

   <div class="pair" markdown="1">
   ![सिर्फ़ BDC-30P की कॉन्फ़िग रखें…](yt:tKfVU1n5TjA@1:44)
   ![…और उसका नाम बदलकर config.yaml करें।](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. कोड विंडो के अंदर क्लिक करें, **Ctrl+Shift+P** दबाएँ, `Upload` टाइप करें और
   **Upload SPIFFS to Pico/ESP8266/ESP32** पर क्लिक करें। `Connecting....` पर **BOOT** को 3 से 5 सेकंड दबाकर रखें।

   ![Upload SPIFFS to Pico/ESP8266/ESP32 चुनें।](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   पक्का करें कि अपलोड सफल हुआ: IDE में **SPIFFS upload completed!** दिखता है।

   ![स्केच डेटा अपलोड पूरा हुआ।](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. अगर यह तुरंत `ERROR: No port specified, check IDE menus.` के साथ फ़ेल हो, तो IDE रीस्टार्ट करें और
   फिर से कोशिश करें। ऐसा अक्सर होता है।

   ![SPIFFS अपलोड का एक आम एरर।](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "अगर स्केच डेटा अपलोड फिर भी फ़ेल हो"
    - `Could not open COM3, the port doesn't exist`: Serial Monitor बंद करें, USB केबल जाँचें,
      फिर से कोशिश करें।
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: `data` में किसी फ़ाइल का नाम 30
      कैरेक्टर से लंबा है।
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: IDE में गलत बोर्ड चुना गया है।

    और जानकारी के लिए परिशिष्ट B देखें।

7. SPIFFS Upload आउटपुट टैब बंद करें, Serial Monitor फिर से खोलें और **EN** दबाएँ। ESP32
   `config.yaml` लोड करता है और WiFi कॉन्फ़िगरेशन मोड में चला जाता है:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![कॉन्फ़िग लोड हो गई; WiFi कॉन्फ़िगरेशन के लिए तैयार।](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## अगर आप Arduino IDE 1.8.19 इस्तेमाल करते हैं {: #ide1-upload }

अगर आप IDE 2.x इस्तेमाल करते हैं, तो यह सेक्शन छोड़ दें। IDE 1.8.19 में ऊपर के दोनों सेक्शन की जगह
ये स्टेप्स अपनाएँ।

### फ़र्मवेयर अपलोड करें

1. `kaiaai-esp32` स्केच खोलें। अगर IDE लाइब्रेरी या बोर्ड अपडेट का सुझाव दे, तो मना कर दें।
2. ESP32 को USB से अपने PC से जोड़ें, बोर्ड का पावर स्विच **off** रहे।

   ![USB केबल ESP32 में लगाएँ।](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module** चुनें।

   ![ESP32 Dev Module चुनें।](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. **Tools → Port** में अपना COM पोर्ट चुनें।
5. **Upload** (दाईं ओर का तीर) पर क्लिक करें। पहली बार कंपाइल होने में समय लगता है।
6. जब आउटपुट में `Connecting....` दिखे, तो **BOOT** को 3 से 5 सेकंड तक दबाकर रखें।

   ![अब BOOT को 3–5 सेकंड दबाएँ।](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "वीडियो रिकॉर्ड होने के बाद से"
    कुछ ESP32 बोर्डों में BOOT दबाने की ज़रूरत नहीं होती; अगर इसके बिना अपलोड सफल हो जाए, तो ठीक है। अगर
    यह `Failed to connect to ESP32: No serial data received` के साथ फ़ेल हो, तो फिर से कोशिश करें और
    `Connecting...` दिखते ही BOOT दबाएँ।

7. अपलोड पूरा होने का इंतज़ार करें और पक्का करें कि यह सफल हुआ: आउटपुट
   `Hash of data verified.` और `Hard resetting via RTS pin...` पर खत्म होता है।

   ![IDE 1.8.19 में फ़र्मवेयर अपलोड होता हुआ।](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. **Tools → Serial Monitor** खोलें और baud rate **115200** पर सेट करें।
9. ESP32 का **EN** (रीसेट) बटन दबाएँ।

   ![ESP32 का रीसेट (EN) बटन दबाएँ।](frames/press_esp32_reset.jpg)

10. पक्का करें कि ESP32 नया फ़र्मवेयर बूट करता है और स्केच डेटा माँगता है:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 नया फ़र्मवेयर बूट करता है।](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### स्केच डेटा अपलोड करें

1. **Serial Monitor बंद करें।** खुला रहने पर वह COM पोर्ट को पकड़े रखता है और स्केच डेटा अपलोड
   फ़ेल हो जाता है।
2. **Sketch → Show Sketch Folder** खोलें और `data` फ़ोल्डर में जाएँ।
3. `config_mini_bdc_30p.yaml` को **छोड़कर** हर `.yaml` फ़ाइल डिलीट करें। `favicon.png` और
   `index.html` रहने दें।
4. `config_mini_bdc_30p.yaml` का नाम बदलकर `config.yaml` करें।

   ![इसका नाम बदलकर config.yaml करें।](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. **Tools → ESP32 Sketch Data Upload** चलाएँ।

   ![Tools → ESP32 Sketch Data Upload।](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. जब आउटपुट में `Connecting....` दिखे, तो **BOOT** को 3 से 5 सेकंड तक दबाकर रखें।

   <div class="pair" markdown="1">
   ![आउटपुट में Connecting… दिखता है।](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…अब BOOT को 3–5 सेकंड दबाएँ।](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. पक्का करें कि अपलोड सफल हुआ: स्टेटस बार में **SPIFFS Image Uploaded** दिखता है और आउटपुट
   `Hash of data verified.` और `Hard resetting via RTS pin...` पर खत्म होता है।

   ![स्केच डेटा अपलोड सफल।](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "अगर स्केच डेटा अपलोड फ़ेल हो"
    - `Could not open COM3, the port doesn't exist`: Serial Monitor बंद करें, USB केबल जाँचें,
      फिर से कोशिश करें।
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: `data` में किसी फ़ाइल का नाम 30
      कैरेक्टर से लंबा है।
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: IDE में गलत बोर्ड चुना गया है।

    और जानकारी के लिए परिशिष्ट B देखें।

8. **Tools → Serial Monitor** फिर से खोलें।
9. ESP32 का **EN** (रीसेट) बटन दबाएँ।
10. पक्का करें कि ESP32 `config.yaml` लोड करता है और WiFi कॉन्फ़िगरेशन मोड में चला जाता है:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 बूट होता है और config.yaml लोड करता है।](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## रोबोट की WiFi कॉन्फ़िगर करें

कॉन्फ़िगरेशन (AP) मोड में ESP32 अपना खुद का हॉटस्पॉट `KAIA.AI` बनाता है। उससे जुड़ें और एक वेब पेज
के ज़रिए रोबोट को अपनी WiFi का नाम और पासवर्ड, और अपने PC का IP एड्रेस दें, जहाँ ROS2 सॉफ़्टवेयर
चलता है।

1. AP मोड में ESP32 की नीली एक्टिविटी LED **लगातार जलती है**।

   ![एक्टिविटी LED लगातार जल रही है: AP मोड।](yt:tKfVU1n5TjA@4:04)

   | एक्टिविटी LED | रोबोट क्या कर रहा है |
   |---|---|
   | लगातार जलती है | AP मोड, WiFi कॉन्फ़िगरेशन का इंतज़ार |
   | धीमे ब्लिंक, हर सेकंड एक बार | आपकी WiFi से जुड़ रहा है |
   | बहुत धीमे ब्लिंक, हर 20 सेकंड में एक बार | WiFi से जुड़ा है, ROS2 PC से जुड़ रहा है |
   | तेज़ ब्लिंक | ROS2 PC से जुड़ा है |

2. अपने PC पर PowerShell या `cmd.exe` में चलाएँ:

    ```
    ipconfig
    ```

3. **Wireless LAN adapter Wi-Fi** के नीचे **IPv4 Address** नोट करें (वीडियो में `192.168.1.113`),
   VMware या किसी दूसरे वर्चुअल एडैप्टर का नहीं।

   ![Wi-Fi एडैप्टर का IPv4 Address नोट करें।](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. अपने PC को खुले **KAIA.AI** नेटवर्क से जोड़ें।

   ![KAIA.AI से जुड़ें।](yt:tKfVU1n5TjA@4:34)

5. **Kaia.ai Robot Configurator** खोलने के लिए ब्राउज़र में `http://192.168.4.1` पर जाएँ।

   ![Kaia.ai Robot Configurator।](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. **SSID 2.4GHz** में अपनी WiFi का नाम और **WiFi Password** में उसका पासवर्ड डालें।
7. **Local PC IPv4** में स्टेप 3 वाला अपने PC का IPv4 एड्रेस डालें और **Connect** पर क्लिक करें।

   ![WiFi और PC का IP भरें, फिर Connect पर क्लिक करें।](yt:tKfVU1n5TjA@5:06)

!!! warning "सिर्फ़ 2.4 GHz WiFi"
    ESP32 5 GHz का उपयोग नहीं कर सकता। अगर आपके राउटर के नेटवर्क नाम अलग-अलग हैं, तो 2.4 GHz वाला डालें
    (वीडियो में `NETGEAR48`, `NETGEAR48_5G` नहीं)।

8. पेज सेव की गई सेटिंग्स के साथ **Connecting to WiFi...** दिखाता है (`dest_port 8888` वह पोर्ट है जिससे
   रोबोट आपके PC तक पहुँचता है)। रोबोट इन्हें `/network.yaml` में सेव करता है, रीस्टार्ट होता है और आपकी
   WiFi से जुड़ जाता है:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![रोबोट रीस्टार्ट होकर आपकी WiFi से जुड़ गया।](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. आगे बढ़ने से पहले पक्का करें कि आपका PC फिर से आपकी WiFi से जुड़ गया है।

!!! note "अगर आपके PC का IP एड्रेस बदल जाए"
    उदाहरण के लिए राउटर रीस्टार्ट होने के बाद, रोबोट WiFi से तो जुड़ता है, पर PC को नहीं ढूँढ पाता।
    रोबोट की WiFi सेटिंग्स रीसेट करें (इस अध्याय के अंत में) और नया एड्रेस डालें।

## अपने PC पर रोबोट सॉफ़्टवेयर लॉन्च करें

1. पक्का करें कि Docker Desktop चल रहा है।

   ![Docker Desktop चलना ज़रूरी है।](yt:tKfVU1n5TjA@5:30)

2. पक्का करें कि आपका X सर्वर चल रहा है; यह रोबोट सॉफ़्टवेयर की विंडो (RViz) आपके डेस्कटॉप पर
   दिखाता है। वीडियो में यह VcXsrv है, जो XLaunch से शुरू होता है: **Display number** को `0` पर सेट
   करें, फिर **Finish** तक **Next** पर क्लिक करते जाएँ।

   ![XLaunch में Display number को 0 पर सेट करें।](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Windows PowerShell खोलें और रोबोट सॉफ़्टवेयर का कंटेनर शुरू करें:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron कंटेनर शुरू करें।](yt:tKfVU1n5TjA@5:54)

   प्रॉम्प्ट कुछ ऐसा बदल जाता है: `root@6028bbee19de:/ros_ws#`, यानी कंटेनर के अंदर एक Linux शेल।
   रोबोट PC से पोर्ट 8888/udp पर बात करता है, इसीलिए `dest_port 8888` है।

!!! tip "अगर docker run फ़ेल हो"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: Docker Desktop लॉन्च करें।
    - `Conflict. The container name "/makerspet" is already in use`: आपके पिछले सेशन का कंटेनर अभी
      चल रहा है। `docker container stop makerspet` चलाएँ और फिर से कोशिश करें। अगली बार हर शेल को
      विंडो बंद करने की बजाय `exit` से छोड़ें।
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: अपना PC रीबूट करें।

## रोबोट चालू करें और मोटरें टेस्ट करें

1. रोबोट के संदेश देखने के लिए Arduino Serial Monitor खोलें।
2. रोबोट को किसी ऊँची चीज़, जैसे छोटे डिब्बे, पर रखें, ताकि पहिये खुलकर घूम सकें।

   ![पहिये हवा में।](yt:tKfVU1n5TjA@6:10)

3. पावर स्विच **on** करें और **EN** दबाएँ। रोबोट आपकी WiFi से जुड़ता है और आपके PC तक पहुँचने की
   कोशिश करता है (`Connecting to Micro-ROS agent 192.168.1.113 ...`)। अगर WiFi फ़ेल हो, तो **EN** फिर से दबाएँ।
4. कंटेनर शेल में चलाएँ:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![असली रोबोट वाली launch चलाएँ।](yt:tKfVU1n5TjA@6:26)

5. रोबोट जुड़ जाता है, और Serial Monitor समय-समय पर स्टेटस दिखाता है:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![रोबोट Serial Monitor में अपना स्टेटस बताता है।](frames/telem_robot_status.jpg)

6. एक्टिविटी LED अब तेज़ी से ब्लिंक करती है।

!!! tip "स्टेटस लाइन पढ़ें"
    `Telem` LiDAR की स्पीड, पहियों की स्पीड, बैटरी वोल्टेज और WiFi सिग्नल (RSSI) दिखाती है। **LiDAR RPM
    शून्य नहीं होना चाहिए।** अगर यह `0.00` पर ही रहे, तो LiDAR के तार जाँचें और देखें कि `config.yaml`
    आपके LiDAR से मेल खाती है (डिफ़ॉल्ट रूप से LD14P)।

!!! update "वीडियो रिकॉर्ड होने के बाद से: एंटीवायरस"
    एंटीवायरस सॉफ़्टवेयर रोबोट के आपके PC से कनेक्शन को रोक सकता है। मेरे Avast ने दिसंबर 2025 में ये
    पोर्ट ब्लॉक करना शुरू कर दिया। अगर रोबोट WiFi से जुड़ जाता है पर PC से कभी नहीं जुड़ता, तो अपना
    एंटीवायरस बंद करके देखें।

!!! tip "WiFi से जुड़ा है, पर PC से नहीं?"
    अगर `Connecting to Micro-ROS agent ...` बिना `success` के बार-बार आता है:

    - जाँचें कि कंटेनर में `physical.launch.py` चल रहा है।
    - जाँचें कि रोबोट और PC एक ही नेटवर्क पर हैं, और वह नेटवर्क डिवाइसों को आपस में बात करने से नहीं
      रोकता ("client isolation"), जैसा कैफ़े, रेस्टोरेंट और यूनिवर्सिटी के नेटवर्क अक्सर करते हैं।
    - जाँचें कि आपके PC का IP एड्रेस बदला नहीं है।
    - पक्का करें कि आपका PC आने वाले लोकल कनेक्शन स्वीकार करता है और आपका एंटीवायरस उन्हें ब्लॉक नहीं
      कर रहा (ऊपर वाला बॉक्स देखें)।

    और जानकारी के लिए परिशिष्ट B देखें।

7. Windows Terminal में **Alt+Shift+-** दबाकर विंडो को आड़ा बाँटें, ताकि दूसरा PowerShell पैनल
   (pane) खुल जाए।
8. उसके अंदर क्लिक करें और चल रहे कंटेनर में एक और शेल खोलें:

    ```
    docker exec -it makerspet bash
    ```

9. टेलीऑपरेशन ऐप चलाएँ:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![कंटेनर का दूसरा शेल teleop_keyboard चलाता है।](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "एडवांस्ड: कमांड हिस्ट्री"
    कंटेनर शेल में रोबोट की आम कमांड एक-एक करके देखने के लिए **up** और **down** ऐरो कीज़ दबाएँ। Docker
    इमेज बनाते समय ये bash हिस्ट्री में पहले से डाल दी गई थीं।

10. टेलीऑप पैनल चुना हुआ रखकर पहिये चलाएँ:
    - आगे की ओर अधिकतम स्पीड तक बढ़ाने के लिए **w** बार-बार दबाएँ। Serial Monitor में पहियों का RPM
      बढ़ता देखें।
    - धीमा करने और पीछे चलाने के लिए **x** कई बार दबाएँ।
    - रोकने के लिए **space** दबाएँ, फिर दाईं ओर घुमाने के लिए **d**।
    - रोकने के लिए **space** दबाएँ, फिर बाईं ओर घुमाने के लिए **a**।
    - रोकने के लिए **space** दबाएँ।

    ![अधिकतम स्पीड पर पहिये।](yt:tKfVU1n5TjA@7:12)

अगर दोनों पहिये सही दिशा में घूमते हैं, तो मोटरें काम कर रही हैं। अगर कोई पहिया नहीं घूमता, उल्टा
घूमता है या सिर्फ़ पूरी स्पीड पर चलता है, तो परिशिष्ट B देखें।

## LiDAR जाँचें

1. पावर बंद करें और USB केबल निकाल दें।
2. LiDAR को **हेक्स बटन M3 स्क्रू** से LiDAR पोस्ट पर फिर से लगाएँ।

   ![LiDAR फिर से लगाएँ।](yt:tKfVU1n5TjA@7:48)

3. किसी PowerShell पैनल के अंदर क्लिक करें और उसे बाँटने के लिए **Alt+Shift+-** दबाएँ। अगर पैनल गलत
   जगह खुले, तो उसमें `exit` टाइप करें और फिर से कोशिश करें।
4. एक और कंटेनर शेल खोलें और LiDAR विज़ुअलाइज़ेशन शुरू करें:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![तीसरा शेल RViz खोलता है।](yt:tKfVU1n5TjA@8:14)

   एक खाली RViz विंडो खुलती है।

5. रोबोट ऑन करें। RViz में सफ़ेद बिंदु वह हैं जो LiDAR देखता है; लाल तीर दिखाता है कि रोबोट किस ओर
   मुँह किए है।

   ![RViz में लाइव LiDAR स्कैन।](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz नहीं खुलता?"
    `could not connect to display host.docker.internal:0.0` का मतलब है कि आपका X सर्वर नहीं चल रहा।
    इसे शुरू करें (display number 0) और कमांड फिर से चलाएँ।

!!! note
    WiFi पर कभी-कभार `message(s) lost` और `RESULT_CRC_ERROR` लाइनें आना सामान्य है। इन्हें कम रखने के
    लिए रोबोट को मज़बूत WiFi सिग्नल दें और रोबोट चलते समय नेटवर्क को शांत रखें: उदाहरण के लिए, उसी WiFi
    पर किसी दूसरे PC या फ़ोन पर वीडियो स्ट्रीम न करें।

## बंद करें

1. रोबोट बंद करें।
2. हर शेल में **Ctrl+C** दबाएँ।
3. हर शेल में `exit` टाइप करें। `docker run` वाले शेल से बाहर निकलने पर कंटेनर रुक जाता है, और `--rm`
   उसे हटा देता है, ताकि अगली बार नाम खाली रहे।

आगे, आप अपनी जगह का मैप बनाएँगे और रोबोट को बाधाओं से बचते हुए खुद चलाएँगे।

## रोबोट की WiFi सेटिंग्स रीसेट करें

WiFi नेटवर्क या अपने PC का IP एड्रेस बदलने के लिए:

1. ESP32 को पावर दें (USB या बैटरी)।
2. **EN** दबाएँ, फिर 1 सेकंड के अंदर **BOOT** दबाकर रखें। LED बहुत तेज़ी से ब्लिंक करती है।
3. तब तक दबाए रखें जब तक LED लगातार न जलने लगे।
4. **BOOT** छोड़ दें। ESP32 रीबूट होकर AP मोड में आता है; ऊपर की तरह WiFi फिर से कॉन्फ़िगर करें।

<div class="pair" markdown="1">
![EN दबाएँ, फिर BOOT दबाकर रखें।](yt:tKfVU1n5TjA@9:16)
![BOOT छोड़ें: WiFi कॉन्फ़िगरेशन मोड।](yt:tKfVU1n5TjA@9:24)
</div>

पूरा डॉक्यूमेंटेशन और समस्या-निवारण:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) और परिशिष्ट B।
