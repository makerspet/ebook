# परिशिष्ट B. समस्या-निवारण और FAQ

सबसे आम समस्याएँ, लक्षण के हिसाब से। सबसे नया वर्शन
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) पर है।

सुराग दो जगह देखें:

- **ESP32।** इसे USB से जोड़ें, Arduino का Serial Monitor 115200 baud पर खोलें और EN (रीसेट) दबाएँ।
  फ़र्मवेयर अपना कॉन्फ़िगरेशन, कनेक्शन की प्रगति और टेलीमेट्री दिखाता है (B.9 देखें)।
- **ROS2।** जिस शेल में आपने इसे लॉन्च किया, उसका आउटपुट पढ़ें।

## B.1 मदद कहाँ मिलेगी

अगर इस परिशिष्ट में आपकी समस्या नहीं है, तो यहाँ पूछें:

- सपोर्ट फ़ोरम पर: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)।
- [Maker's Pet Discord सर्वर](https://discord.gg/3y2JKz5T25) पर।

साथ में अपना Serial Monitor आउटपुट, पूरा ROS2 आउटपुट, सटीक `docker run` कमांड, सिस्टम (WSL वाला
Windows, Ubuntu, वर्चुअल मशीन) और वायरिंग की फ़ोटो दें। नेविगेशन की समस्याओं के लिए RViz और टर्मिनल की
स्क्रीन रिकॉर्डिंग और रोबोट का फ़ोन से बना वीडियो भी जोड़ें।

## B.2 पावर और बैटरियाँ

### बैटरी जुड़ी है, पर पावर नहीं आ रही

- बोर्ड का ON/OFF स्विच जाँचें।
- जाँचें कि बैटरी के तार सही स्क्रू टर्मिनल में हैं और अच्छा संपर्क बना रहे हैं। बोर्ड के पावर टर्मिनल पर
  वोल्टेज नापें।
- पोलैरिटी जाँचें। **उल्टी पोलैरिटी से बोर्ड जल जाएगा।**
- होल्डर में बैटरियों को हल्का हिलाएँ। हर बैटरी का वोल्टेज और होल्डर के टर्मिनल पर वोल्टेज नापें।
- जाँचें कि स्विच ON होने पर ESP32 की पावर LED जलती है।

### क्या मैं 6×AA की जगह 18650 Li-Ion बैटरियाँ इस्तेमाल कर सकता हूँ?

BDC-30P बोर्ड अल्कलाइन बैटरियों के लिए बना है और इसमें रिचार्जेबल सेल के लिए **कोई ऑन-बोर्ड
सुरक्षा नहीं** है। अगर फिर भी आप इन्हें इस्तेमाल करते हैं, तो 120 mm बेस में 2-सेल 18650 होल्डर आ जाता
है:

- सीरीज़ में **protected** (सुरक्षा वाले) सेल लगाएँ (शॉर्ट सर्किट, ओवरकरंट, ओवरचार्ज, ओवरडिस्चार्ज वगैरह से)।
- चार्ज करने के लिए सेल निकालकर अपने चार्जर में लगाएँ।
- रोबोट लगातार लगभग 3 A और पीक पर लगभग 5 A तक लेता है; सामान्य खपत इससे काफ़ी कम होती है
  ([बिजली की खपत](#power-consumption) देखें)।

पीछे के पोस्ट बेस के बाहरी खाली छेदों में लगाएँ, बैटरी होल्डर का बैकस्टॉप बैटरी के पीछे दो M3
काउंटरसंक स्क्रू से लगाएँ, और वह चौड़ी LiDAR स्कर्ट इस्तेमाल करें जो पीछे के पोस्ट की जगह से मेल खाती है।

!!! warning
    रिचार्जेबल बैटरियों का उपयोग आपके अपने जोखिम पर है।

!!! tip
    अगर 18650 होल्डर LiDAR पोस्ट से टकराता है, तो अपनी असेंबली को अध्याय 1 में 18650 बदलाव वाली फ़ोटो से
    मिलाएँ: पीछे के पोस्ट बेस के बाहरी खाली छेदों में जाते हैं।

### मोटरें किस बैटरी वोल्टेज पर चलती हैं? (Vbat, Vmot, JP2)

बोर्ड बैटरी वोल्टेज (Vbat) को मोटर वोल्टेज (Vmot) तक **बढ़ाता** है, और इसके लिए लगभग 2 V का मार्जिन
चाहिए:

- 12 V Vmot (JP2 बंद, डिफ़ॉल्ट) के लिए Vbat लगभग 6–10 V होना चाहिए। 3S LiPo (11.1 V) भरोसे से काम नहीं
  करेगा; 2S पैक (लगभग 7.4 V) इस्तेमाल करें।
- 24 V Vmot (JP2 खुला) के लिए Vbat लगभग 6–21 V हो सकता है।

JP2 Vmot आउटपुट चुनता है; यह बैटरी का सीधा वोल्टेज मोटरों तक नहीं पहुँचाता।

### बिजली की खपत {: #power-consumption }

9 V बैटरी के साथ नापा गया: ESP32 WiFi से ROS2 PC से जुड़ा (USB निकला हुआ), LDROBOT LD14P LiDAR चालू और
दो 12 V N20 मोटरें, फ़र्मवेयर 0.8.0-iron:

| स्थिति | बैटरी करंट |
|---|---|
| दोनों मोटरें बंद | लगभग 240 mA |
| दोनों मोटरें पूरी स्पीड पर, बिना लोड के घूमती हुई | लगभग 430–450 mA |

## B.3 मोटरें और एनकोडर

### कोई मोटर नहीं घूमती या अजीब व्यवहार करती है

मैकेनिक्स और वायरिंग से शुरू करें:

- पक्का करें कि बोर्ड पोस्ट का टैब किसी मोटर को न छुए (चित्र देखें)। रुकी हुई मोटर जल सकती है।
- जाँचें कि स्विच ON है और बैटरियाँ जुड़ी और नई हैं।
- **मोटर के कनेक्शन दोबारा जाँचें**, यही सबसे आम समस्या है:
    - मोटर का कनेक्टर हाउसिंग ऊपर खिसककर पिनों से निकल सकता है। उसे पूरा नीचे दबाएँ।
    - पक्का करें कि मोटर के तार सही स्क्रू टर्मिनल में जाते हैं।
    - स्क्रू टर्मिनल का तार टूट सकता है या संपर्क नहीं बना पाता। भरोसेमंद कनेक्शन के लिए अध्याय 1
      का पालन करें।
- हर मोटर पर हरी LED जाँचें। बंद हो तो एनकोडर को पावर नहीं मिल रही: बैटरी, स्विच और दोनों सिरों पर केबल
  के कनेक्शन जाँचें।
- गियरबॉक्स में कचरा न जाने दें; इससे गियर जाम होकर मोटर जल सकती है।
- मोटर के स्क्रू ज़्यादा न कसें। मुड़ा हुआ प्लास्टिक (बेस भी) गियर या एनकोडर डिस्क में अटककर मोटर जला सकता है।
- मोटर का कोर शाफ़्ट घुमाने के लिए मैग्नेट को धीरे से घुमाएँ। यह आसानी से घूमना चाहिए; न घूमे, तो मोटर या उसका गियरबॉक्स जाम हो सकता है।
- मुड़े हुए एनकोडर सेंसर एनकोडर व्हील को छू सकते हैं। उन्हें वापस सीधा करें और जाँचें कि मैग्नेट आसानी से
  घूमता है।

![पोस्ट का टैब मोटर को नहीं छूना चाहिए, जैसा यहाँ हो रहा है।](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

फिर टेस्ट करें: ROS2 में टेलीऑप शुरू करें और मोटरों को आगे घुमाने के लिए **W** दबाएँ।

### मोटर बिल्कुल नहीं हिलती

- देखें कि कोई केबल एनकोडर मैग्नेट को रोक तो नहीं रहा।
- जाँचें कि कोई भी मोटर मैकेनिकली अटकी हुई नहीं है।
- जाँचें कि M1 और M2 तार बोर्ड से मज़बूती से जुड़े हैं।
- जाँचें कि बैटरियाँ नई हैं।

### एक मोटर काम करती है, दूसरी नहीं

दोनों मोटरों की जगह बदलें (अध्याय 1 देखें)। अगर समस्या मोटर के साथ जाती है, तो गड़बड़ मोटर या उसके
केबल में है; अगर उसी तरफ़ रहती है, तो उस तरफ़ के बोर्ड कनेक्शन जाँचें।

### मोटर एक ही दिशा में पूरी स्पीड से घूमती है, चाहे आप कोई भी कमांड दें

आगे, पीछे और रुकना, सबका नतीजा एक ही होता है।

- मोटर के ENCA और ENCB एनकोडर तारों की जगह आपस में बदलें।
- जाँचें कि दोनों एनकोडर तार भरोसे से जुड़े हैं।

### मोटर सिर्फ़ पूरी स्पीड पर घूमती है, पर दिशा बदलती है

शायद किसी एनकोडर तार का कनेक्शन खराब है, बोर्ड पर या मोटर पर।

### दोनों मोटरें एक तय स्पीड पर घूमती हैं और की बार-बार दबाने से वह नहीं बदलती

आमतौर पर यह मोटर वायरिंग की वजह से होता है। M+ और M− और/या ENCA और ENCB की जगह आपस में बदलकर देखें
([forum #63](https://github.com/makerspet/support/discussions/63))।

### मोटर उल्टी दिशा में घूमती है, पर बाकी सही प्रतिक्रिया देती है

मोटर के ENCA और ENCB तारों की जगह बदलें, फिर उसके M1 और M2 तारों की जगह बदलें।

### मोटर असमान रूप से घूमती है

- ढीले तार कनेक्शन जाँचें।
- दूसरी कंपनी की मोटरों (Maker's Pet की नहीं) के साथ आपको `config.yaml` में मोटर के PID गुणांक ट्यून करने
  पड़ सकते हैं।

### मोटर की स्पीड अचानक बदलती है

मोटर के एनकोडर बोर्ड की सोल्डरिंग जाँचें और कोई भी ढीला कंपोनेंट दोबारा सोल्डर करें।

![N20 एनकोडर बोर्ड पर खराब सोल्डर किया गया Hall सेंसर।](yt:jNF1pKFe9b8@0:02)

### पावर ऑन होते ही, WiFi कनेक्ट होने से पहले, मोटर पूरी स्पीड से चलती है

बूट या रीसेट के दौरान ESP32 के कुछ मोटर-ड्राइवर GPIO फ़्लोट करते हैं या HIGH हो जाते हैं, जिससे फ़र्मवेयर
के कंट्रोल लेने तक मोटर पूरी स्पीड से घूमती है। यह वायरिंग की गलती नहीं है। `setup()` की बिल्कुल शुरुआत
में `digitalWrite(pin, LOW);` से उन पिनों को LOW करें।

### मेरी मोटर न घूमती है, न स्पीड बदलती है, न रुकती है (बाहरी मोटर ड्राइवर)

अलग मोटर ड्राइवर बोर्ड के साथ फ़र्मवेयर ड्राइवर के IN1/IN2 इनपुट को PWM देता है। TB6612FNG,
DRV8871, DRV8833, DRV8835 और L298N सभी काम करते हैं। दो बातें ज़रूरी हैं:

1. **ड्राइवर के enable पिन HIGH रखें**, वरना मोटर नहीं हिलेगी। TB6612FNG पर PWMA, PWMB और STBY को
   high से जोड़ें; L298N पर ENA और ENB को (ऑन-बोर्ड जंपर से या 5 V से)। या तो इन्हें तार से high करें,
   या `setup()` की शुरुआत में `digitalWrite(PWMA, HIGH);` (और इसी तरह बाकी) जोड़ें।
2. **`config.yaml` में ड्राइवर का प्रकार सेट करें** (इन ड्राइवरों के लिए `IN1_IN2`) और हर मोटर के GPIO
   मैप करें। अगर कोई पहिया उल्टा घूमे या न रुके, तो उस मोटर के `in1`/`in2`, या उसके एनकोडर के `a`/`b`
   की जगह बदलें।

[TB6612FNG का पूरा उदाहरण](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
नीचे का स्कीमैटिक ([forum #24](https://github.com/makerspet/support/discussions/24)) और
[कॉन्फ़िगरेशन फ़ाइल रेफ़रेंस](https://blog.kaia.ai/kaiaai-configuration-file) देखें। ESP32 की सीमाओं के
भीतर कोई भी GPIO चुनें
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/))।
इस तरह जोड़ा गया L298N बिना बदले फ़र्मवेयर और `config.yaml` के साथ काम करता है
([forum #77](https://github.com/makerspet/support/discussions/77))।

![30-पिन ESP32 से TB6612FNG की वायरिंग; GPIO नंबर सिर्फ़ उदाहरण हैं। forum #24 से।](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### बिल्ट-इन कंट्रोलर वाली BLDC मोटर का उपयोग (ESC-टाइप, FG आउटपुट)

पाँच तार वाली "ESC-टाइप" BLDC मोटरों में ड्राइवर अंदर ही होता है, इसलिए बाहरी ESC की ज़रूरत नहीं।
`config.yaml` में `motor.driver.type: PWM_CW` और `motor.encoder.type: FG` सेट करें, फिर हर तरफ़ के FG,
PWM और CW GPIO मैप करें।

- FG सिर्फ़ स्पीड बताता है, दिशा नहीं; दिशा CW/CCW इनपुट से तय होती है।
- PID को लगभग 1000 PPR चाहिए। कम PPR वाले FG सिग्नल से कम स्पीड पर कंट्रोल झटकेदार हो जाता है।

!!! warning
    BLDC मोटर के PWM और CW इनपुट अंदर से 12 V या 24 V तक pull-up हो सकते हैं, जिससे ESP32 खराब हो
    जाएगा। लॉजिक-लेवल कन्वर्टर इस्तेमाल करें।

### क्या मैं व्हील एनकोडर की जगह IMU (BNO055, MPU6050) इस्तेमाल कर सकता हूँ?

नहीं। IMU का बिल्ट-इन सपोर्ट नहीं है, और RPM कंट्रोल करने के लिए मोटर PID को एनकोडर चाहिए। आप ओडोमेट्री
के बिना मैप बना और नेविगेट कर सकते हैं (`navigation.yaml` में एक विकल्प), पर एनकोडर के बिना नहीं। IMU
डेटा स्ट्रीम करना संभव है, पर आसान नहीं: WiFi/UDP लिंक तेज़ रफ़्तार वाले कुछ IMU पैकेट गिरा देता है।

## B.4 Arduino IDE: कंपाइल और अपलोड

### कंपाइल "This code runs on ESP32" के साथ फ़ेल होता है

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

**Tools → Board → ESP32 Arduino** में अपना बोर्ड चुनें (आमतौर पर ESP32 Dev Module)। अगर ESP32 Arduino
सूची में नहीं है, तो Espressif ESP32 बोर्ड पैकेज जोड़ें (अध्याय 2 और 8)।

### मुझे ESP32 बोर्ड पैकेज का कौन-सा वर्शन इस्तेमाल करना चाहिए?

**2.0.17** इस्तेमाल करें।

- 2.0.15 नहीं: उसका HardwareSerial खराब है, इसलिए LiDAR कोई डेटा नहीं देता। 2.0.16 या नया इस्तेमाल करें।
- 3.x नहीं: उसमें `ledcAttachPin` और `ledcSetup` हटा दिए गए हैं, इसलिए फ़र्मवेयर कंपाइल नहीं होगा।

### "use of deleted function MotorController()" या "ledcAttachPin was not declared"

Arduino IDE 2.x का Library Manager फ़र्मवेयर की MotorController और PID लाइब्रेरी को चुपचाप उसी नाम की
दूसरी लाइब्रेरी से बदल सकता है। फ़र्मवेयर की लाइब्रेरी को वापस अपने Arduino libraries फ़ोल्डर में कॉपी
करें और उनका नाम बदलें (जैसे `MotorController_kaia`)।

स्केच की `#include` लाइनें बदलने की ज़रूरत नहीं: Arduino लाइब्रेरी को उनकी हेडर फ़ाइलों से ढूँढता है,
फ़ोल्डर के नाम से नहीं। दूसरा तरीका: Arduino IDE शुरू से दोबारा इंस्टॉल करें और कोई भी थर्ड-पार्टी
लाइब्रेरी इंस्टॉल न करें; सिर्फ़ फ़र्मवेयर के साथ आने वाली लाइब्रेरी इस्तेमाल करें।

### अपलोड "Failed to connect to ESP32: No serial data received" के साथ फ़ेल होता है

अपलोड `Connecting......` पर रुक जाता है:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

फिर से कोशिश करें, और जैसे ही `Connecting...` दिखे, ESP32 का **BOOT** बटन 3–5 सेकंड दबाए रखें, फिर
छोड़ दें। यही स्केच डेटा (SPIFFS) अपलोड पर भी लागू होता है। कुछ बोर्ड को BOOT की बिल्कुल ज़रूरत नहीं
होती।

### Ubuntu पर अपलोड फ़ेल होता है: "No module named 'serial'"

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

pyserial इंस्टॉल करें (अध्याय 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE को ESP32 का COM पोर्ट नहीं दिखता

- पक्का करें कि ESP32 को पावर मिल रही है और उसकी पावर LED जल रही है।
- दूसरा USB केबल आज़माएँ। कुछ केबल **सिर्फ़ चार्जिंग** वाले होते हैं, उनमें डेटा के तार नहीं होते।
- ESP32 की USB-to-serial चिप खराब हो सकती है। ESP32 को दूसरे PC पर आज़माएँ, और अपने PC पर कोई दूसरा ESP32।

### SPIFFS अपलोड फ़ेल होता है: "No port specified" या "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Arduino IDE रीस्टार्ट करें और फिर से कोशिश करें।

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Serial Monitor बंद करें**, यही सबसे आम वजह है; वह पोर्ट को पकड़े रखता है।
- पक्का करें कि ESP32 जुड़ा है और उसका USB सीरियल पोर्ट काम करता है।
- दूसरा PC या दूसरा ESP32 आज़माएँ।

### SPIFFS अपलोड फ़ेल होता है: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

स्केच के `data` फ़ोल्डर में किसी फ़ाइल का नाम बहुत लंबा है। नाम 30 अक्षरों या उससे कम रखें।

### SPIFFS अपलोड फ़ेल होता है: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Arduino IDE में सही बोर्ड चुनें।

### Arduino IDE 2.x में SPIFFS अपलोड कमांड नहीं दिखती

Arduino IDE 2.x को अलग SPIFFS अपलोड प्लगइन चाहिए (अध्याय 2): प्लगइन के `.arduinoIDE` फ़ोल्डर के अंदर
का सब कुछ `C:\Users\<your user name>\.arduinoIDE\plugins\` में कॉपी करें और IDE रीस्टार्ट करें। अगर
कमांड फिर भी न दिखे, तो 2.x के साथ-साथ Arduino IDE 1.8.19 उसके SPIFFS प्लगइन के साथ इंस्टॉल करें
([forum #87](https://github.com/makerspet/support/discussions/87))।

### Ubuntu पर SPIFFS अपलोड बिना किसी वजह के फ़ेल होता है

प्लगइन इमेज बनाता है, अपलोड की कोशिश करता नहीं दिखता, और फ़ेल हो जाता है:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

इसकी जगह स्केच डेटा Windows PC से अपलोड करें। एक बिल्डर को Ubuntu 24.04 पर Arduino IDE 1.8.19 के साथ
हर बार यह दिखा; Windows पर Arduino IDE 2.x ने काम किया
([forum #70](https://github.com/makerspet/support/discussions/70))।

### Serial Monitor में बेमतलब अक्षर (garbage) दिखते हैं

- Serial Monitor को 115200 baud पर सेट करें।
- ESP32 का EN (रीसेट) बटन दबाएँ। फ़र्मवेयर अपलोड के ठीक बाद अक्सर ऐसे अक्षर दिखते हैं।

### कौन-से ESP32 बोर्ड सपोर्टेड हैं?

ESP32, ESP32-S3 और ESP32-E। हर एक के लिए फ़र्मवेयर के
[data फ़ोल्डर](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) में एक मिलती-जुलती
कॉन्फ़िग फ़ाइल है। किट का बोर्ड डिफ़ॉल्ट
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml) इस्तेमाल करता है।

!!! warning
    साधारण ESP32 पर ESP32-S3 की कॉन्फ़िग (या इसका उल्टा) से बोर्ड बार-बार WiFi सेटअप (AP) मोड में बूट हो
    सकता है: कॉन्फ़िग में रीसेट बटन का GPIO अलग होता है, इसलिए बटन हमेशा दबा हुआ लगता है।

## B.5 WiFi और ROS2 PC से कनेक्ट करना

### ESP32 की एक्टिविटी LED क्या बताती है

| LED | मतलब |
|---|---|
| लगातार जलती है | AP मोड: ESP32 सेटअप के लिए अपना `KAIA.AI` WiFi हॉटस्पॉट चलाता है |
| धीरे ब्लिंक, हर सेकंड एक बार | आपके WiFi से कनेक्ट हो रहा है |
| बहुत धीरे ब्लिंक, हर 20 सेकंड में एक बार | WiFi से जुड़ा, ROS2 PC से कनेक्ट हो रहा है |
| तेज़ ब्लिंक | ROS2 PC से जुड़ा |

### WiFi कॉन्फ़िगरेशन रीसेट कैसे करें

अपने WiFi का नाम और पासवर्ड या अपने PC का IP एड्रेस फिर से डालने के लिए:

1. ESP32 को पावर दें (USB या बैटरी)।
2. ESP32 का रीसेट (EN) बटन दबाएँ।
3. एक सेकंड के भीतर BOOT दबाकर रखें। LED बहुत तेज़ ब्लिंक करती है।
4. BOOT तब तक दबाए रखें जब तक LED लगातार न जलने लगे।
5. BOOT छोड़ दें। ESP32 AP (WiFi कॉन्फ़िगरेशन) मोड में रीस्टार्ट होता है।
6. अपने फ़ोन या PC को `KAIA.AI` WiFi से जोड़ें, `http://192.168.4.1` खोलें, अपनी सेटिंग्स डालें
   और **Connect** पर क्लिक करें। Connect सेटिंग्स सहेजकर ESP32 को रीस्टार्ट करता है; कोई Save बटन नहीं है।

!!! tip
    `KAIA.AI` से जुड़े रहते हुए आप देख सकते हैं कि ESP32 ने क्या सहेजा है:
    `http://192.168.4.1/network.yaml` (WiFi सेटिंग्स) और `http://192.168.4.1/config.yaml`
    (बोर्ड कॉन्फ़िगरेशन) ([forum #93](https://github.com/makerspet/support/discussions/93))।

### ESP32 WiFi से कनेक्ट नहीं होता

- डाला गया WiFi नाम और पासवर्ड जाँचें।
- आपका WiFi **2.4 GHz** होना चाहिए; ESP32 5 GHz सपोर्ट नहीं करता।
- ESP32 का रीसेट (EN) बटन दबाएँ। WiFi सही कॉन्फ़िगर हो, तो इससे अक्सर मदद मिलती है।
- पक्का करें कि आपने अपने बोर्ड के लिए सही `config.yaml` अपलोड किया है (अगली एंट्री देखें)।
- WiFi कॉन्फ़िगरेशन रीसेट करें (ऊपर देखें) और अपनी सेटिंग्स फिर से डालें।

### ESP32 हमेशा WiFi सेटअप शुरू करता है: "BOOT button pressed"

ESP32 कभी आपके WiFi से नहीं जुड़ता। इसके बजाय, हर बार शुरू होने पर Serial Monitor BOOT बटन को दबा हुआ
दिखाता है और ESP32 अपना `KAIA.AI` सेटअप हॉटस्पॉट शुरू कर देता है, जबकि आप बटन को छू भी नहीं रहे:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

BOOT बटन लगभग पक्का ठीक है। स्केच डेटा में आपके बोर्ड के लिए गलत `config.yaml` है। फ़र्मवेयर जिन बोर्ड
को सपोर्ट करता है, वे BOOT बटन के लिए अलग-अलग GPIO पिन इस्तेमाल करते हैं। किसी दूसरे बोर्ड के लिए लिखी
कॉन्फ़िग ऐसे पिन की ओर इशारा करती है जिसे आपका बोर्ड इस्तेमाल नहीं करता, और फ़र्मवेयर उस पिन को दबाए गए
बटन की तरह पढ़ता है।

इसे ठीक करने के लिए, अपने बोर्ड से मेल खाती कॉन्फ़िग को स्केच डेटा के रूप में अपलोड करें (अध्याय 3)। किट
के Maker's Pet BDC-30P ड्राइवर बोर्ड और Maker's Pet ESP32-E 30-पिन मॉड्यूल के लिए यह डिफ़ॉल्ट
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml) है।

### ESP32 WiFi से जुड़ जाता है, पर ROS2 PC से नहीं

Serial Monitor बिना `success` के बार-बार `Connecting to Micro-ROS agent ...` दिखाता रहता है।

- पक्का करें कि `kaiaai/kaiaai:iron` कंटेनर चल रहा है और उसके अंदर आपने
  `ros2 launch kaiaai_bringup physical.launch.py` लॉन्च किया है।
- पक्का करें कि रोबोट और PC एक ही लोकल WiFi नेटवर्क पर हैं।
- कैफ़े, रेस्टोरेंट और यूनिवर्सिटी का WiFi अक्सर डिवाइसों को आपस में बात करने से रोकता है ("client
  isolation")। फ़ोन के हॉटस्पॉट से टेस्ट करें
  ([forum #69](https://github.com/makerspet/support/discussions/69))।
- पक्का करें कि आपके PC का फ़ायरवॉल आने वाले लोकल कनेक्शन स्वीकार करता है।
- अपना एंटीवायरस बंद करके देखें। (Avast ने दिसंबर 2025 में इन पोर्ट को ब्लॉक करना शुरू किया।)
- जाँचें कि कहीं आपके PC का IP एड्रेस बदल तो नहीं गया। अगर बदला है, तो WiFi कॉन्फ़िगरेशन रीसेट करें और
  नया एड्रेस डालें।

- आखिरी उपाय के तौर पर, `docker run` कमांड में पब्लिश किए गए पोर्ट को अपने PC के IPv4 एड्रेस से
  बाँधें। इससे एक Windows यूज़र की समस्या हल हुई, जो रोबोट को ping कर पा रहे थे
  ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### बार-बार CRC एरर या "message(s) lost"

ROS2 आउटपुट में बार-बार `RESULT_CRC_ERROR` और `N message(s) lost` लाइनें (और RViz में "queue full" के
साथ अटकना) का मतलब लगभग हमेशा गिरे हुए WiFi पैकेट होते हैं, LiDAR की खराबी नहीं।

- रोबोट और PC को WiFi राउटर के पास रखें।
- एक अलग 2.4 GHz नेटवर्क इस्तेमाल करें, और रोबोट चलते समय WiFi का भारी उपयोग न करें: वीडियो स्ट्रीमिंग,
  बड़े डाउनलोड, क्लाउड सिंक (जैसे OneDrive)।
- जाँचें कि PC में CPU या मेमोरी की कमी न हो, और बैटरी कम न हो।
- ESP32 के PCB एंटीना के ऊपर और नीचे कुछ सेंटीमीटर तक कॉपर और दूसरे बोर्ड न हों, और एंटीना/USB वाला सिरा
  बाहर की ओर हो। ESP32 को LiDAR और मेन बोर्ड के बीच न दबाएँ। ऐसा मॉड्यूल बेहतर है जिसका एंटीना बोर्ड के
  किनारे से बाहर निकला हो।
- अगर यह सिर्फ़ एक रोबोट पर होता है, तो कोई भरोसेमंद, ठीक चलने वाला ESP32 आज़माएँ। कुछ मॉड्यूल ठीक से
  ट्रांसमिट नहीं करते ([forum #47](https://github.com/makerspet/support/discussions/47))।

### Serial Monitor में Micro-ROS एरर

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

ESP32 का रीसेट (EN) बटन दबाएँ।

## B.6 PC पर Docker और ROS2

### `docker run` या `docker pull` फ़ेल होता है: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker इंजन नहीं चल रहा। Docker Desktop शुरू करें और फिर से कोशिश करें।

### `docker run` फ़ेल होता है: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

अपना Windows PC रीबूट करें।

### `docker run` फ़ेल होता है: कंटेनर का नाम "/makerspet" पहले से इस्तेमाल में है

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

पिछली बार का `makerspet` कंटेनर अब भी चल रहा है। उसे रोकें और `docker run` फिर से चलाएँ:

```
docker container stop makerspet
```

इससे बचने के लिए, काम खत्म होने पर सिर्फ़ PowerShell विंडो बंद करने के बजाय कंटेनर के सभी शेल से
`exit` करें।

### RViz या कोई दूसरा GUI शुरू नहीं होता: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Windows पर कोई भी GUI लॉन्च करने से पहले X सर्वर शुरू करें। Ubuntu पर जाँचें कि आपने Ubuntu वाला
`docker run` कमांड (अध्याय 8) इस्तेमाल किया है, Windows वाला नहीं।

### X11 काम नहीं कर रहा: GUI को VNC से देखें

VNC इस्तेमाल करें (जैसे, Mac पर XQuartz की जगह); TigerVNC और Xfce इमेज में हैं। कंटेनर और VNC सर्वर
शुरू करें, फिर किसी VNC viewer को `localhost:5901` पर कनेक्ट करें:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Ctrl-C के बाद भी ROS2 कमांड बंद नहीं होती

कंटेनर की किसी दूसरी Bash विंडो से `ps -al` से प्रोसेस की सूची देखें और अटकी हुई `ros2` और `python3`
प्रोसेस को उनके PID से `kill` करें (यहाँ 334 और 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Windows पर WSL2 इंस्टॉल फ़ेल होता है

Microsoft के [WSL इंस्टॉलेशन निर्देश](https://learn.microsoft.com/en-us/windows/wsl/install)
और [WSL troubleshooting पेज](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting) देखें।
आखिरी उपाय के तौर पर Ubuntu को वर्चुअल मशीन में चलाएँ (परिशिष्ट A); ROS2 धीमा (laggy) चलेगा।

### कंटेनर रीस्टार्ट करने पर अपने बदलाव कैसे बचाएँ?

इमेज से बना नया कंटेनर पुराने कंटेनर के अंदर किए गए बदलाव खो देता है। चल रहे कंटेनर को इमेज में कमिट
करें; PC से बाहर बैकअप रखने के लिए उसे अपनी Docker Hub रिपॉज़िटरी में push करें:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Jazzy इमेज के लिए `kaiaai/kaiaai:jazzy` इस्तेमाल करें।

!!! warning
    ऐसी इमेज कमिट या पब्लिश न करें जिसमें गोपनीय जानकारी हो, जैसे आपके WiFi का पासवर्ड।


### एक PC से एक से ज़्यादा रोबोट चलाना

सबसे आसान: हर रोबोट के लिए एक Docker कंटेनर, हर एक का अपना `--name` और होस्ट UDP पोर्ट। हर रोबोट की WiFi
कॉन्फ़िगरेशन में उसका पोर्ट डालें:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

असली टॉपिक namespacing के लिए `/ros_ws/src/makerspet_mini/config` में YAML फ़ाइलें बदलें (जैसे
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), Turtlebot3
की तरह। Jazzy इमेज में हर कंटेनर को अपना नेटवर्क मिलता है, इसलिए `--ipc=host` की ज़रूरत नहीं।

### ROS2 वाला हिस्सा Raspberry Pi (ARM64) पर चलाना

Docker इमेज सिर्फ़ x86-64 के लिए है, इसलिए Raspberry Pi जैसे ARM64 बोर्ड पर ROS2 सीधे (नेटिव) इंस्टॉल करें:

1. Pi पर Ubuntu 22.04 इंस्टॉल करें।
2. ROS2 Iron इंस्टॉल करें,
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   से (या ROS2 Iron के आधिकारिक Ubuntu निर्देशों से)।
3. Kaia.ai ऐड-ऑन इंस्टॉल करें,
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh) से।

ROS2 Jazzy के लिए Ubuntu 24.04 के साथ
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
और [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh) इस्तेमाल करें।

!!! note
    किट के रोबोट पर कोई Raspberry Pi नहीं है; Pi सिर्फ़ PC की जगह लेता है।

## B.7 LiDAR

इस क्रम में जाँचें: LiDAR घूमता है, ESP32 उसका डेटा पकड़ता है, डेटा ROS2 तक पहुँचता है।

### LiDAR नहीं घूमता

रोबोट के ROS2 PC से जुड़ते ही LiDAR घूमना शुरू कर देना चाहिए। अगर ऐसा न हो:

- LiDAR की वायरिंग जाँचें।
- जाँचें कि आपका मॉडल [सपोर्टेड LiDAR मॉडल की सूची](https://github.com/kaiaai/kaiaai) में है।
- पक्का करें कि फ़र्मवेयर और ROS2 दोनों आपके मॉडल के लिए कॉन्फ़िगर हैं (नीचे देखें)। दोनों में डिफ़ॉल्ट
  LDROBOT LD14P है।

### जाँचें कि ESP32 LiDAR डेटा पकड़ता है

LiDAR घूमते समय Serial Monitor की टेलीमेट्री देखें। **LiDAR RPM शून्य नहीं होना चाहिए:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` का मतलब है कि ESP32 को LiDAR डेटा नहीं मिल रहा। वायरिंग और मॉडल कॉन्फ़िगरेशन जाँचें।

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    मिलते-जुलते दिखने वाले मॉडल ज़रूरी नहीं कि कम्पैटिबल हों। LDROBOT LD14 (LD14P नहीं) वाले एक बिल्डर को
    `LiDAR RPM 0.00` दिखा और RViz में कोई स्कैन नहीं; LD14P से यह ठीक हो गया
    ([forum #62](https://github.com/makerspet/support/discussions/62))।

### जाँचें कि LiDAR डेटा ROS2 तक पहुँचता है

RViz लॉन्च करें:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

आपको LiDAR के लाइव पॉइंट दिखने चाहिए। अगर नहीं, तो ROS2 टर्मिनल का आउटपुट पढ़ें:

- दिखाया गया LiDAR मॉडल (`LDS model ...`) जाँचें। अगर वह आपका नहीं है, तो ROS2 वाला हिस्सा गलत कॉन्फ़िगर
  है (नीचे देखें)।
- CRC एरर और "message(s) lost" लाइनें देखें। ये अस्थिर WiFi से होती हैं (B.5), और ROS2 कॉन्फ़िगरेशन में
  गलत LiDAR मॉडल से भी।

![अपेक्षित LiDAR मॉडल दिखाया गया है; "message(s) lost" का मतलब गिरे हुए WiFi पैकेट। forum #25 से।](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### LD14P के अलावा कोई दूसरा LiDAR इस्तेमाल करना

मॉडल **दो** जगह बदलें:

1. **फ़र्मवेयर।** `config.yaml` के `lidar:` सेक्शन में अपने मॉडल को छोड़कर हर `model:` लाइन को कमेंट
   कर दें, फिर स्केच डेटा फिर से अपलोड करें। बूट होने पर Serial Monitor में `LIDAR model` और आपका मॉडल
   दिखना चाहिए।
2. **ROS2।** कंटेनर में `/ros_ws/src/makerspet_mini/config/telem.yaml` में `lidar_model` सेट करें
   (जैसे `3IROBOTIX-DELTA-2G`)। बदलाव बचाए रखने के लिए कंटेनर को कमिट करें (B.6)।

([forum #25](https://github.com/makerspet/support/discussions/25)।) वायरिंग गाइड (अंग्रेज़ी में):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![BDC-30P के LiDAR पोर्ट से जुड़ा Delta-2G। forum #25 से।](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![LDS02RR कनेक्टर का पिनआउट। forum #45 से।](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Delta-2G का TX 3.3 V नहीं, 5 V देता है। आप TX के साथ सीरीज़ में एक रेज़िस्टर (100 Ω से 10 kΩ)
    लगा सकते हैं ([forum #25](https://github.com/makerspet/support/discussions/25))।

### LDS02RR के लिए सस्ता DIY अडैप्टर

अगर आधिकारिक LDS02RR अडैप्टर की शिपिंग बहुत महँगी है, तो LiDAR मोटर को TB6612FNG से चलाएँ, जिसे
[LDS02RR-ADPT-V030 स्कीमैटिक](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf)
के हिसाब से जोड़ा गया हो। कनेक्टर की जगह प्रोडक्ट की फ़ोटो में दिखती है (और ऊपर का पिनआउट,
[forum #45](https://github.com/makerspet/support/discussions/45) से), इसलिए आपको हाउसिंग खोलने की ज़रूरत
नहीं। अडैप्टर की मैन्युफ़ैक्चरिंग (CAM/CPL) फ़ाइलें अब जारी नहीं की जातीं।

### LiDAR UART के लिए ESP32 के कौन-से पिन? (ESP32-S3, WROVER)

- **ESP32-S3:** हार्डवेयर सीरियल पोर्ट 1, GPIO17 (TX) और GPIO18 (RX) पर।
- **ESP32-WROVER:** GPIO16 और GPIO17 PSRAM के लिए आरक्षित हैं। LiDAR का TX/RX GPIO32/33 पर ले जाएँ।

अगर LiDAR स्पीड पकड़ने से पहले बंद हो जाता है (मोटर RPM एरर), तो `scan_rpm_err_thresh` बढ़ाएँ ताकि उसे
स्पीड पकड़ने का समय मिले।

## B.8 मैपिंग और नेविगेशन

### पहले अपनी जगह तैयार करें

- उन चीज़ों को (जैसे, कार्डबोर्ड से) ढक दें जिन्हें LiDAR पहचान नहीं सकता: काली (न चमकने वाली) और
  पारदर्शी चीज़ें, लेज़र प्लेन से नीचे की चीज़ें, बहुत पतली चीज़ें जैसे बारीक और विरल जाली, शीशे और बहुत
  चमकदार चीज़ें, और ऐसी रोशनी में रखी चीज़ें जिसमें near-infrared ज़्यादा हो (धूप, फ़िलामेंट वाले बल्ब)।
- रोबोट मोटे कालीन या लगभग 5 mm (1/5″) से ऊँची दहलीज़ पर नहीं चढ़ सकता।
- मैपिंग के दौरान दृश्य स्थिर रखें; दरवाज़े न खोलें, न बंद करें।
- सामान कम करें, और बाधाओं के बीच काफ़ी जगह छोड़ें।
- ढलानों को रोक दें। ढलान वाला फ़र्श LiDAR के लेज़र प्लेन को झुका देता है और मैप बिगाड़ देता है।

### "Goal Failed" एरर

रोबोट को सुरक्षित रास्ता नहीं मिल रहा, आमतौर पर इसलिए कि बाधाएँ एक-दूसरे के बहुत पास हैं। वह ऐसा रास्ता
नहीं लेता जो किसी बाधा के बहुत पास से गुज़रे, भले ही वह उसे छूए नहीं।

- पक्का करें कि आपका मैप साफ़ है।
- बाधाएँ हटाएँ, और बची हुई बाधाओं के बीच काफ़ी जगह छोड़ें।

![एक साफ़ मैप।](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

धीमा PC भी नेविगेशन फ़ेल कर सकता है।
`Transform data too old when converting from odom to map` जैसे एरर का मतलब है कि ओडोमेट्री प्रोसेस करने
में बहुत समय लगा। भारी प्रोग्राम बंद करें, या तेज़ PC इस्तेमाल करें।

स्पीड, इन्फ़्लेशन रेडियस (रोबोट बाधाओं से कितनी दूरी रखता है) और दूसरी सेटिंग्स कंटेनर में
`/ros_ws/src/makerspet_mini/config/navigation.yaml` में हैं
([GitHub पर](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml))। ट्यूनिंग के
लिए "ROS2 Nav2 tuning" सर्च करें; अगर आपको बेहतर वैल्यू मिलें, तो कृपया उन्हें फ़ोरम पर शेयर करें।

!!! note
    अगर आपने रोबोट का साइज़ बदला है (आपका अपना बिल्ड), तो उसे फ़र्मवेयर के `config.yaml`, URDF और शायद
    `navigation.yaml` में भी अपडेट करें
    ([forum #60](https://github.com/makerspet/support/discussions/60))।

### मैप तिरछा या बिगड़ा हुआ है

धीरे-धीरे मैप बनाएँ, सीधे चलते हुए भी और मुड़ते हुए भी; तेज़ हरकत से SLAM मैप को बुरी तरह तिरछा कर देता
है। पहले `ros2 launch kaiaai_bringup monitor_robot.launch.py` से सेंसर जाँचें, फिर टेलीऑप से चलाकर मैप
बनाएँ। एक आसान कमरे से शुरू करें (बीच में एक बाधा)।

अगर मैप खास तौर पर रोबोट के चलते समय बिगड़ता है, तो एनकोडर कैलिब्रेशन भी जाँचें (आगे देखें)।

### मैप बिगड़ता है, या रोबोट मैप से बाहर चला जाता है (एनकोडर कैलिब्रेशन)

पहिये की असली स्पीड शायद कमांड की गई स्पीड से मेल नहीं खाती, आमतौर पर इसलिए कि `config.yaml` में एनकोडर
PPR (pulses per revolution, प्रति चक्कर पल्स) गलत है।

1. लाइव वैल्यू पढ़ें:

        ros2 param get /pet motor.encoder.ppr

    ये भी काम के हैं: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` और `base.wheel.track`।

2. पहिये के एक पूरे चक्कर में एनकोडर टिक गिनें और 4 से भाग दें। फ़र्मवेयर quadrature edges के लिए
   कॉन्फ़िगर किए गए PPR को 4 से गुणा करता है, इसलिए 1× वाली वैल्यू डालें।
3. सही PPR और ऐसा Max RPM सेट करें जिस तक मोटर सच में पहुँच सके, फिर स्केच डेटा फिर से अपलोड करें।


### रोबोट के सीधे चलने पर स्कैन या मैप बगल की ओर खिसकता है

अगर सीधे चलते समय स्कैन या मैप रोबोट के साथ खिसकता है, पर मुड़ना सही दिखता है (और ओडोमेट्री कैलिब्रेटेड
है), तो LiDAR अपने URDF फ़्रेम के मुकाबले घूमा हुआ लगा है। laser joint के `rpy` में उतना ही yaw ऑफ़सेट
जोड़ें; 180 डिग्री घुमाकर लगे LiDAR के लिए 3.14 rad जोड़ें।

### नेविगेशन के दौरान रोबोट बहुत धीरे चलता है

नेविगेशन की स्पीड टेलीऑप नहीं, Nav2 कंट्रोलर तय करता है। `navigation.yaml` में `controller_server`
सेक्शन के `FollowPath` के नीचे:

- `max_vel_x`: आगे की अधिकतम स्पीड m/s में (डिफ़ॉल्ट 0.22), सबसे अहम। इसे धीरे-धीरे बढ़ाएँ, जैसे
  0.30 तक, और `max_speed_xy` को भी उतना ही सेट करें।
- `max_vel_theta`: मुड़ने की अधिकतम स्पीड rad/s में (डिफ़ॉल्ट 1.0)।
- `acc_lim_x` और `acc_lim_theta`: लक्ष्य स्पीड जल्दी पाने के लिए चाहें तो इन्हें बढ़ाएँ।

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
में ड्राइवट्रेन की सीमा `max_lin_vel: 0.4` m/s और `max_ang_vel: 7.72` rad/s दी गई है (200 RPM
मोटर के लिए, 90% पर घटाई गई), इसलिए `max_vel_x` को 0.4 से काफ़ी नीचे रखें। ज़्यादा स्पीड पर प्लानर को
प्रतिक्रिया का कम समय मिलता है, इसलिए वैल्यू छोटे-छोटे कदमों में बढ़ाएँ और टेस्ट करें।

बदलाव के बाद नेविगेशन launch फिर से शुरू करें। बदलाव बचाए रखने के लिए कंटेनर को उसी इमेज टैग के साथ
कमिट करें जो आप चलाते हैं:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### रोबोट खटखट की आवाज़ करता है

अगर आपने पार्ट्स 3D प्रिंट किए हैं, तो कैस्टर व्हील के लिए अपने स्लाइसर में **Seam Position** को
**Random** पर सेट करें, वरना सीम से खटखट हो सकती है। पहियों के लिए भी ऐसा ही करें, वरना रोबोट हल्का
डगमगा सकता है (परिशिष्ट D)।

## B.9 Serial Monitor का संदर्भ आउटपुट

### सही बूट: WiFi और ROS2 PC से जुड़ा

रीसेट के बाद ठीक काम करता रोबोट (boot ROM की लाइनें छोड़ दी गई हैं):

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

यह बैटरी बंद रखकर USB पावर पर कैप्चर किया गया था, इसलिए लगभग 1 V और LiDAR RPM शून्य है। बैटरी चालू होने
पर आपकी बैटरी का वोल्टेज और शून्य से ज़्यादा LiDAR RPM दिखना चाहिए (B.7)।

आउटपुट जहाँ रुकता है, वह बताता है कि कहाँ देखना है:

- `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` पर रुकता है: WiFi सेटअप मोड। `KAIA.AI` से
  जुड़ें और उसे कॉन्फ़िगर करें (B.5)।
- `Connecting to WiFi ...` दोहराता है: "ESP32 WiFi से कनेक्ट नहीं होता" देखें (B.5)।
- `Connecting to Micro-ROS agent ...` दोहराता है: "ESP32 WiFi से जुड़ जाता है, पर ROS2 PC से नहीं"
  देखें (B.5)।

### फ़र्मवेयर अपलोड हुआ, पर स्केच डेटा नहीं

किट का ESP32-E यह दिखाता है:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

स्केच डेटा अपलोड करें (अध्याय 3)।
