# 8. Windows की जगह Ubuntu PC का उपयोग करें

वीडियो (अंग्रेज़ी में): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

यह अध्याय अध्याय 2 और 3 को **Ubuntu 22.04** वाले PC पर दोहराता है। फ़र्क ये हैं: आप अपने यूज़र को
सीरियल पोर्ट का एक्सेस देते हैं, ESP32 अपलोडर के लिए ज़रूरी दो Python हिस्से इंस्टॉल करते हैं, Docker
Desktop की जगह Docker Engine इस्तेमाल करते हैं, और X सर्वर चलाने की जगह अपना X11 डिस्प्ले कंटेनर के साथ
शेयर करते हैं। जो स्टेप Windows जैसे ही हैं, उन्हें छोटा रखा गया है और वे अध्याय 3 का हवाला देते हैं।

लगभग एक घंटा रखें, साथ में Docker इमेज डाउनलोड होने का समय। आपको असेंबल किया हुआ रोबोट, ESP32 के लिए
एक USB केबल और एक 2.4 GHz WiFi नेटवर्क चाहिए।

![Ubuntu 22.04 पर सॉफ़्टवेयर इंस्टॉल और रोबोट चालू करना (bring-up)।](yt:fHPyjVdTNg4@0:21)

## Arduino IDE 1.8.19 इंस्टॉल करें

1. arduino.cc पर **Software** पर क्लिक करें, नीचे **Legacy IDE (1.8.X)** तक स्क्रॉल करें और **Linux 64
   bits** के लिए **Arduino IDE 1.8.19** डाउनलोड करें। (**Just download** से दान वाला स्टेप छूट जाता है।)

   ![64-bit Linux के लिए Legacy IDE 1.8.19 डाउनलोड करें।](yt:fHPyjVdTNg4@0:38)

2. एक टर्मिनल खोलें: **Apps** ग्रिड पर क्लिक करें, `terminal` टाइप करें, Terminal आइकन पर राइट-क्लिक
   करें और **Add to Favorites** चुनें।
3. आर्काइव अनपैक करें (फ़ाइल के नाम पूरे करने के लिए **Tab** दबाएँ):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Arduino आर्काइव अनपैक हो रहा है।](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. इंस्टॉल स्क्रिप्ट चलाएँ। यह आपका पासवर्ड माँगती है, क्योंकि यह पूरे सिस्टम के लिए इंस्टॉल करती है:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![इंस्टॉल स्क्रिप्ट "done!" के साथ पूरी होती है।](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. **Apps** में **Arduino IDE** को Favorites में जोड़ें और उसे लॉन्च करें।

## ESP32 टूलचेन जोड़ें

अध्याय 3 जैसा ही।

1. **File → Preferences** में, **Additional Boards Manager URLs** में यह पेस्ट करें:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Espressif बोर्ड्स का URL जोड़ना।](yt:fHPyjVdTNg4@1:58)

2. **Tools → Board → Boards Manager** में **Type** को **Contributed** पर सेट करें, **esp32 by
   Espressif Systems** ढूँढें, **2.0.17** चुनें और **Install** पर क्लिक करें।

   ![esp32 वर्शन 2.0.17 इंस्टॉल करें।](yt:fHPyjVdTNg4@2:12)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module** चुनें।

   ![ESP32 Dev Module चुनें।](yt:fHPyjVdTNg4@2:25)

!!! update "वीडियो रिकॉर्ड होने के बाद से"
    ESP32 बोर्ड पैकेज **2.0.17** पर ही रहें। 2.0.15 में HardwareSerial खराब है: फ़र्मवेयर कंपाइल
    हो जाता है, पर LiDAR कोई डेटा नहीं देता। 3.x में `ledcAttachPin`/`ledcSetup` हटा दिए गए हैं, जिनकी
    फ़र्मवेयर को ज़रूरत है।

## सीरियल पोर्ट का एक्सेस लें और pyserial इंस्टॉल करें

Ubuntu पर सिर्फ़ `dialout` ग्रुप के सदस्य ही सीरियल पोर्ट खोल सकते हैं, और ESP32 अपलोडर
(`esptool.py`) को Python से जुड़े दो सुधार चाहिए।

1. अपने यूज़र को `dialout` में जोड़ें (वीडियो में `YOUR_USERNAME` की जगह `ilia` है):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **अपना PC रीबूट करें**, ताकि ग्रुप की सदस्यता लागू हो जाए।

3. pip और Python की सीरियल लाइब्रेरी इंस्टॉल करें:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial इंस्टॉल हो गया।](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   `pyserial-miniterm` और `pyserial-ports` के आपके PATH में न होने वाली चेतावनी को अनदेखा करें; Arduino
   IDE इनका उपयोग नहीं करता।

!!! tip "अपलोड \"No module named 'serial'\" के साथ फ़ेल होता है"
    pyserial के बिना अपलोड `ModuleNotFoundError: No module named 'serial'` और
    `Error compiling for board ESP32 Dev Module.` पर खत्म होता है। ऊपर की दोनों कमांड चलाएँ और फिर से
    अपलोड करें।

## फ़र्मवेयर डाउनलोड करें और उसे स्केचबुक में कॉपी करें

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) पर **Releases** पर क्लिक करें,
   सबसे नई रिलीज़ के नीचे **Assets** खोलें और **Source code (tar.gz)** डाउनलोड करें।

   ![फ़र्मवेयर की सबसे नई रिलीज़ डाउनलोड करें।](yt:fHPyjVdTNg4@3:21)

2. इसे अनपैक करें और इसकी सामग्री अपनी स्केचबुक, `~/Arduino`, में कॉपी करें। वीडियो में रिलीज़ 0.8.4
   है; आप अपनी फ़ाइल का वर्शन नंबर इस्तेमाल करें:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` में `kaiaai-esp32` (स्केच), `libraries`, `LICENSE`, `README.md` और `tools` दिखने चाहिए।
   `tools` में **ESP32 Sketch Data Upload** के लिए **ESP32FS** प्लगइन है, इसलिए Windows के उलट आपको
   अलग से SPIFFS प्लगइन इंस्टॉल नहीं करना पड़ता।

3. ESP32 के अपलोड टूल `python` को कॉल करते हैं, लेकिन Ubuntu 22.04 में सिर्फ़ `python3` है। दोनों को
   लिंक करें:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![फ़र्मवेयर कॉपी हो गया और python लिंक बन गया।](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` का मतलब है कि लिंक पहले से
    मौजूद है (जैसे, `python-is-python3` से); यह स्टेप छोड़ दें।

## फ़र्मवेयर अपलोड करें

1. Arduino IDE को रीस्टार्ट करें, ताकि वह नई लाइब्रेरी और ESP32FS पहचान ले।
2. `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` खोलें (**File → Open**)।
3. रोबोट प्लग इन करने से **पहले**, **Tools → Port** में दिख रहे पोर्ट नोट कर लें। मेरे PC पर सिर्फ़
   `/dev/ttyS0` है, जो एक बिल्ट-इन सीरियल पोर्ट है।

   ![प्लग इन करने से पहले सिर्फ़ /dev/ttyS0 दिखता है।](yt:fHPyjVdTNg4@4:23)

4. रोबोट का पावर स्विच **OFF** रखकर ESP32 प्लग इन करें।
5. **Tools → Port** में नया पोर्ट चुनें, आमतौर पर `/dev/ttyUSB0`।

   ![/dev/ttyUSB0 चुनें।](yt:fHPyjVdTNg4@4:39)

    !!! tip
        या प्लग इन करने से पहले और बाद में `ls /dev/ttyUSB*` चलाएँ; जो नई एंट्री दिखे, वही आपका रोबोट है।

6. **Upload** पर क्लिक करें। जब आउटपुट में `Connecting....` दिखे, तो **BOOT** को 3–5 सेकंड दबाए रखें।

   ![IDE के कनेक्ट होते समय BOOT को 3–5 सेकंड दबाए रखें।](yt:fHPyjVdTNg4@4:50)

## कॉन्फ़िगरेशन डेटा अपलोड करें

स्केच के `data` फ़ोल्डर में YAML फ़ाइलें हैं, जो बोर्ड के ESP32 पिन और रोबोट की खूबियाँ (बेस और पहिये का
व्यास, पहियों के बीच की दूरी, मोटर का प्रकार, एनकोडर पल्स वगैरह) बताती हैं।

1. **Ctrl+K** (**Sketch → Show Sketch Folder**) दबाएँ और `data` फ़ोल्डर खोलें।
2. अपने बोर्ड और रोबोट वाली YAML फ़ाइल रखें और बाकी `config*.yaml` फ़ाइलें डिलीट कर दें।
   BLD-120MM-PACK (Mini बॉडी, BDC-30P बोर्ड) के लिए `config_mini_bdc_30p.yaml` रखें।

   ![config_mini_bdc_30p.yaml रखें।](yt:fHPyjVdTNg4@5:12)

3. उसका नाम बदलकर `config.yaml` करें।

   ![नाम बदलकर config.yaml करें।](yt:fHPyjVdTNg4@5:22)

4. ESP32 को अनप्लग करें और फिर से प्लग इन करें।
5. **Tools → ESP32 Sketch Data Upload** चुनें और कनेक्ट होते समय **BOOT** को 3–5 सेकंड दबाए रखें।

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. पूरा होने पर ESP32 को अनप्लग करके फिर से प्लग इन करें।

!!! update "Ubuntu पर SPIFFS अपलोड फ़ेल होता है"
    Ubuntu का SPIFFS प्लगइन कभी-कभी इमेज बना लेता है (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    और फिर अपलोड की कोशिश किए बिना `SPIFFS Upload failed!` दिखा देता है। ऐसा हो, तो डेटा एक बार Windows PC
    से अपलोड करें (अध्याय 3), फिर Ubuntu का उपयोग जारी रखें।

## रोबोट का WiFi कॉन्फ़िगर करें

1. **Tools → Serial Monitor** को **115200** baud पर खोलें। आपको फ़र्मवेयर वर्शन,
   `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` और
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` दिखने चाहिए।
2. अपने PC का IP एड्रेस कॉपी करें (ध्यान दें, `I` बड़ा है):

    ```bash
    hostname -I
    ```

   ![WiFi सेटअप तैयार (ऊपर); PC का IP एड्रेस (नीचे)।](yt:fHPyjVdTNg4@6:21)

    !!! note
        अगर कई एड्रेस दिखें (उनमें से एक Docker का हो सकता है), तो अपने घर के नेटवर्क वाला चुनें, जैसे
        `192.168.1.x`।

3. अपने PC को **KAIA.AI** WiFi नेटवर्क से जोड़ें।
4. `http://192.168.4.1` खोलें, **SSID 2.4GHz** और **WiFi Password** में अपने 2.4 GHz नेटवर्क की जानकारी
   डालें, **Local PC IPv4** में अपने PC का IP पेस्ट करें और **Connect** पर क्लिक करें।

   ![Kaia.ai Robot Configurator पेज।](yt:fHPyjVdTNg4@6:51)

5. अपने PC को फिर से अपने लोकल WiFi से जोड़ें।
6. Serial Monitor में रोबोट `Connecting to WiFi ...` दिखाता है; अगर यह वहीं अटका रहे, तो **EN** (रीसेट)
   दबाएँ। कनेक्ट होने पर यह `/network.yaml` लोड करता है, बोर्ड और LiDAR मॉडल दिखाता है, और आपके PC के IP
   के साथ `Connecting to Micro-ROS agent 192.168.1.139 ...` दोहराता रहता है। यह सामान्य है: ROS2 अभी चल
   नहीं रहा।

   ![रोबोट आपके WiFi नेटवर्क से जुड़ जाता है।](yt:fHPyjVdTNg4@7:28)

## Docker Engine इंस्टॉल करें

1. Docker का [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) पेज खोलें।
2. **Install using the apt repository** के नीचे स्टेप 1 (*Set up Docker's apt repository*) कॉपी करें
   और उसे अपने टर्मिनल में चलाएँ। इसे Docker के पेज से ही कॉपी करें, क्योंकि वे इसे अपडेट करते रहते हैं।

   ![Docker के पेज से स्टेप 1 कॉपी करें।](yt:fHPyjVdTNg4@7:51)

3. स्टेप 2 (*Install the Docker packages*) चलाएँ। वीडियो के समय यह था:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Docker पैकेज इंस्टॉल हो रहे हैं।](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. इसे टेस्ट करें; आपको **Hello from Docker!** दिखना चाहिए:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker इंस्टॉल हो गया।](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    यहाँ हर `docker` कमांड `sudo` से शुरू होती है। इसे हटाने के लिए Docker के
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) देखें।

## रोबोट सॉफ़्टवेयर की इमेज डाउनलोड करें

1. [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) को **Launch ROS2/Kaia.ai
   (Docker only)** पर खुला रखें; इसकी `# Ubuntu` वाली लाइनें ही नीचे की कमांड हैं।
2. इमेज पुल करें (कई गीगाबाइट):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron पुल हो रही है।](yt:fHPyjVdTNg4@8:54)

## Terminator इंस्टॉल करें

**Terminator** एक विंडो को उन तीन-चार शेल में बाँट देता है जिनकी आपको ज़रूरत होगी।

1. इसे इंस्टॉल करें:

    ```bash
    sudo apt install terminator
    ```

   ![Terminator इंस्टॉल हो रहा है।](yt:fHPyjVdTNg4@9:13)

2. **Terminator** को Favorites में जोड़ें और लॉन्च करें।
3. इसे दो पैनल में बाँटने के लिए **Ctrl+Shift+O** दबाएँ (या राइट-क्लिक करके **Split Horizontally**)।

   ![Ctrl+Shift+O विंडो को बाँट देता है।](yt:fHPyjVdTNg4@9:37)

## रोबोट सॉफ़्टवेयर लॉन्च करें

1. **ऊपर** वाले पैनल में कंटेनर शुरू करें (अध्याय 3 के `docker run` का Ubuntu वर्शन):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Windows से तुलना:

   - `-v ~/maps:/root/maps` मैप को `c:\maps` की जगह `~/maps` में सहेजता है।
   - `-p 8888:8888/udp` रोबोट के micro-ROS एजेंट का पोर्ट है; `-p 4430:4430/tcp` वही अतिरिक्त पोर्ट है
     जो Windows पर है।
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` और `/tmp/.X11-unix` व `${XAUTHORITY}` वॉल्यूम RViz को
     आपके डेस्कटॉप पर दिखने देते हैं, इसलिए X सर्वर की ज़रूरत नहीं पड़ती।

2. **नीचे** वाले पैनल में कंटेनर का दूसरा शेल खोलें:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![दोनों पैनल कंटेनर के प्रॉम्प्ट root@...:/ros_ws# पर।](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## रोबोट को चालू करें

यहाँ से आगे सब कुछ अध्याय 3 की तरह ही काम करता है।

1. ऊपर वाले पैनल में bring-up शुरू करें:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROS एजेंट पोर्ट 8888 पर शुरू होता है।](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. USB केबल निकालें, अगर LiDAR हटाया था तो उसे लगाएँ, और रोबोट को **ON** करें।

3. रोबोट कनेक्ट होता है, ऊपर वाला पैनल टेलीमेट्री दिखाता है और LiDAR घूमने लगता है।

   ![रोबोट कनेक्ट होते ही LiDAR घूमने लगता है।](yt:fHPyjVdTNg4@10:41)

    !!! note
        कभी-कभार दिखने वाली `1 message(s) lost` और `RESULT_CRC_ERROR` लाइनें खोए हुए WiFi पैकेट हैं और
        नुकसानदेह नहीं हैं। अगर ये लगातार स्क्रॉल हों या RViz अटक जाए, तो परिशिष्ट B में "बार-बार CRC
        एरर" देखें।

4. नीचे वाले पैनल में कीबोर्ड टेलीऑपरेशन शुरू करें:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** आगे चलाता है, **x** पीछे ले जाता है, **a** और **d** बाएँ और दाएँ मोड़ते हैं, **space** रोकता है।

   ![नीचे वाले पैनल में टेलीऑप।](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## रोबोट को देखें (विज़ुअलाइज़ेशन)

1. ऊपर वाले पैनल पर राइट-क्लिक करें, **Split Horizontally** चुनें और कंटेनर का एक और शेल खोलें:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. विज़ुअलाइज़ेशन लॉन्च करें:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![तीन पैनल: bring-up, मॉनिटर और टेलीऑप।](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz में LiDAR स्कैन और दिशा बताने वाला लाल तीर दिखता है। टेलीऑप पैनल से रोबोट चलाएँ और स्कैन को
   हिलते हुए देखें।

   ![d, a और space से चलाते समय RViz।](yt:fHPyjVdTNg4@11:44)

## बंद करें

1. RViz बंद करें।
2. हर पैनल में **Ctrl+C** दबाएँ।
3. ऊपर वाले पैनल में `exit` टाइप करें। `--rm` कंटेनर को हटा देता है और बाकी शेल भी बंद हो जाते हैं।
   Terminator बंद करें।

   ![हर पैनल में Ctrl+C, फिर ऊपर वाले पैनल में exit।](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

अगली बार बस कंटेनर शुरू करें, `physical.launch.py` चलाएँ और रोबोट ON करें। आगे के अध्यायों में जहाँ
Windows वाला `sudo docker run` दिखाया गया है, वहाँ इस अध्याय वाला इस्तेमाल करें।

!!! tip "Ubuntu पर मैपिंग"
    कंटेनर में `/root/maps` में सहेजे गए मैप आपके PC पर `~/maps` में आते हैं। सिमुलेशन के लिए
    `-p 4430:4430/tcp` हटा दें:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## दूसरे विकल्प

**Docker के बिना ROS2।** Ubuntu 22.04 पर [github.com/kaiaai/install](https://github.com/kaiaai/install)
की दो स्क्रिप्ट से ROS2 Iron और Kaia.ai पैकेज इंस्टॉल करें। इन्हें अपने सामान्य यूज़र से चलाएँ; जब
`sudo` की ज़रूरत होगी, ये आपका पासवर्ड माँगेंगी:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

जहाँ भी यह अध्याय `sudo docker exec -it makerspet bash` चलाता है, वहाँ उसकी जगह एक साधारण टर्मिनल खोलें।

**ROS2 Jazzy।** Jazzy इमेज, `kaiaai/kaiaai:jazzy`, Linux पर `start_jazzy.sh` से शुरू होती है:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Docker के बिना, Ubuntu 24.04 पर:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy इमेज: जब भी --net=host इस्तेमाल करें, --ipc=host जोड़ें"
    Jazzy इमेज ROS2 मैसेज shared memory से भेजती है, और `start_jazzy.sh` में `--net=host` है। अपने
    `docker run` में `--net=host` के साथ `--ipc=host` जोड़ें। इसके बिना, कंटेनर के बाहर के ROS2 नोड
    (आपके PC पर या किसी दूसरे `--net=host` कंटेनर में) उसके टॉपिक तो देखते हैं, पर कोई मैसेज नहीं पाते।
    कंटेनर के अंदर के नोड और रोबोट, दोनों तरह से काम करते हैं।

**Raspberry Pi और दूसरे ARM64 बोर्ड।** Docker इमेज सिर्फ़ x86-64 के लिए है। Pi पर Ubuntu 22.04
इंस्टॉल करें और ऊपर की दो Iron स्क्रिप्ट चलाएँ (या ROS2 Iron के आधिकारिक Ubuntu .deb निर्देशों का पालन
करें)। Jazzy के लिए Ubuntu 24.04 और दो Jazzy स्क्रिप्ट इस्तेमाल करें।

**Windows पर वर्चुअल मशीन में Ubuntu।** अगर WSL2 काम न करे, तो आप यह अध्याय Ubuntu 22.04 VM में कर
सकते हैं। मैं इसकी सलाह नहीं देता: मेरे अनुभव में VM से ROS2 धीमा (laggy) हो जाता है। आप फ़र्मवेयर
Windows से भी अपलोड कर सकते हैं (अध्याय 3) और VM में सिर्फ़ ROS2 चला सकते हैं।
