# 2. Windows PC पर सॉफ़्टवेयर सेट अप करें

वीडियो (अंग्रेज़ी में): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

इस अध्याय के दो हिस्से हैं। पहले, ESP32 टूलचेन और रोबोट फ़र्मवेयर के साथ Arduino IDE इंस्टॉल करें,
और जाँचें कि फ़र्मवेयर कंपाइल होता है। फिर, PC की ओर का वह सॉफ़्टवेयर इंस्टॉल करें जो रोबोट को
कंट्रोल करता है: ROS2 Linux पर चलता है, इसलिए आप WSL2, Docker Desktop, एक X सर्वर (Linux के GUI
प्रोग्राम देखने के लिए) और PowerShell जोड़ेंगे, फिर रोबोट सॉफ़्टवेयर की इमेज डाउनलोड करेंगे।

आपको कम से कम 8 GB RAM और इंटरनेट कनेक्शन वाला Windows 10 (या नया) PC चाहिए, रोबोट नहीं। बड़े
डाउनलोड और एक-दो रीबूट के लिए तैयार रहें।

!!! note
    Ubuntu Linux पर हैं, तो सीधे अध्याय 8 पर जाएँ। सिर्फ़ सिमुलेशन (अध्याय 6) के लिए Arduino वाला हिस्सा
    छोड़ दें: WSL2, Docker Desktop, X सर्वर और PowerShell इंस्टॉल करें, और Docker इमेज डाउनलोड करें।

!!! tip "कौन-सा Arduino IDE?"
    Arduino IDE 2.x और 1.8.19 दोनों काम करते हैं। मैं **1.8.19** की सलाह देता हूँ: यह आज़माया हुआ है और
    फ़्रीज़ है, इसलिए आपके नीचे से बदलेगा नहीं, जबकि 2.x ने मुझे कुछ परेशानियाँ दी हैं। यह अध्याय पहले
    2.x बताता है, फिर [1.8.19](#if-you-prefer-arduino-ide-1-8-19)।

## Arduino IDE 2 इंस्टॉल करें

1. arduino.cc पर **Software** खोलें और **Arduino IDE 2.x** के नीचे पहला **Windows** विकल्प डाउनलोड
   करें (Win 10 and newer, 64 bits)। वीडियो में Arduino IDE 2.3.4 इस्तेमाल हुआ था।
   ![Arduino IDE 2 के डाउनलोड विकल्प।](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. इंस्टॉलर चलाएँ, डिफ़ॉल्ट सेटिंग्स स्वीकार करें और IDE लॉन्च करें। अगर Windows Firewall पूछे, तो
   **Allow** पर क्लिक करें।

## Espressif ESP32 टूलचेन जोड़ें

रोबोट का दिमाग एक ESP32 है, इसलिए IDE को Espressif का ESP32 कंपाइलर और SDK चाहिए।

1. **File → Preferences** पर जाएँ। **Additional boards manager URLs** में यह URL पेस्ट करें और
   **OK** पर क्लिक करें:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: Espressif का URL पेस्ट करें और OK पर क्लिक करें।](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. **Tools → Board → Boards Manager** पर जाएँ।
3. `Espressif` खोजें। **esp32 by Espressif Systems** के लिए वर्शन **2.0.17** चुनें, सबसे नया नहीं,
   और **INSTALL** पर क्लिक करें। फिर IDE बंद कर दें।
   ![वर्शन 2.0.17 चुनें।](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "वीडियो रिकॉर्ड होने के बाद से"
    ESP32 बोर्ड पैकेज **2.0.17** पर ही रहें:

    - **2.0.15** नहीं: इसका HardwareSerial खराब है, इसलिए फ़र्मवेयर कंपाइल तो होता है, पर LiDAR से
      कोई डेटा नहीं आता। 2.0.16 या नया चलता है; 2.0.17 की सलाह दी जाती है।
    - **3.x** नहीं: इसमें `ledcAttachPin`/`ledcSetup` हटा दिए गए हैं, जिनका फ़र्मवेयर उपयोग करता है।

## रोबोट फ़र्मवेयर प्रोजेक्ट डाउनलोड करें {: #download-the-robot-firmware-project }

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) पर जाएँ और
   **Releases** पर क्लिक करें।
   ![kaiaai/firmware रिपॉज़िटरी; Releases दाईं ओर है।](yt:IOQBNl0O_tI@1:34)
2. सबसे नई रिलीज़ में **Assets** खोलें और **Source code (zip)** डाउनलोड करें।
   ![Source code (zip) डाउनलोड करें।](yt:IOQBNl0O_tI@1:38)
3. ZIP खोलें (लिखते समय `firmware-0.8.6.zip`) और उसके `firmware-*` फ़ोल्डर में जाएँ। इसमें
   `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` और कुछ फ़ाइलें हैं।
   ![firmware-* फ़ोल्डर के अंदर।](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. उस फ़ोल्डर की **हर चीज़** अपने Arduino स्केच फ़ोल्डर में कॉपी करें, जो आमतौर पर
   `Documents\Arduino` होता है। इससे फ़र्मवेयर प्रोजेक्ट और उसकी ज़रूरी लाइब्रेरियों के टेस्ट किए
   हुए वर्शन इंस्टॉल हो जाते हैं।
   ![हर चीज़ अपने स्केच फ़ोल्डर में कॉपी करें।](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    आपका स्केच फ़ोल्डर **File → Preferences** में **Sketchbook location** के रूप में दिखता है।
    OneDrive हो, तो यह OneDrive के अंदर हो सकता है, जैसा वीडियो में है।

## Arduino IDE प्लगइन इंस्टॉल करें

`arduino-spiffs-upload` प्लगइन बाद में रोबोट की कॉन्फ़िगरेशन फ़ाइलें ESP32 पर अपलोड करता है।

1. ZIP में `.arduinoIDE` में जाएँ, फिर `plugins` में।
2. उसकी हर चीज़ अपने Arduino IDE प्लगइन फ़ोल्डर में कॉपी करें; फ़ोल्डर न हो, तो बना लें:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    `YourUserName` की जगह अपना Windows यूज़र नेम लिखें।

    ![arduino-spiffs-upload-1.1.5.vsix को अपने .arduinoIDE\plugins फ़ोल्डर में कॉपी करें।](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## फ़र्मवेयर कंपाइल करें

1. Arduino IDE लॉन्च करें। अगर यह लाइब्रेरी या बोर्ड अपडेट का सुझाव दे, तो **LATER** पर क्लिक करें।
   नए वर्शन से कंपाइलेशन टूट सकता है।
   ![अपडेट के सुझावों पर LATER क्लिक करें।](yt:IOQBNl0O_tI@2:20)
2. **File → Open** पर जाएँ और अपने स्केच फ़ोल्डर से `kaiaai-esp32` स्केच खोलें।
3. बोर्ड सिलेक्टर पर क्लिक करें, **Select other board and port** चुनें, `doit` खोजें,
   **DOIT ESP32 DEVKIT V1** चुनें और **OK** पर क्लिक करें। कंपाइल करने के लिए पोर्ट की ज़रूरत नहीं है।
   ![DOIT ESP32 DEVKIT V1 चुनें।](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. **Verify** (सही का निशान) पर क्लिक करें। कंपाइल होने में कुछ मिनट लग सकते हैं, और अंत में कोई एरर
   नहीं होना चाहिए, बस मेमोरी का सारांश।
   ![फ़र्मवेयर कंपाइल हो गया।](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "वीडियो रिकॉर्ड होने के बाद से"
    Arduino IDE 2.x का Library Manager साथ आई `MotorController` और `PID` लाइब्रेरियों को चुपचाप दूसरे
    लेखकों की इसी नाम वाली लाइब्रेरियों से बदल सकता है, जिससे
    `use of deleted function MotorController()` या `ledcAttachPin was not declared` जैसे एरर आते हैं।
    इससे बचने के लिए `Documents\Arduino\libraries` में kaiaai लाइब्रेरियों का नाम बदल दें (उदाहरण के लिए
    `MotorController_kaia`)।

!!! tip "कंपाइल एरर: `#error This code runs on ESP32`"
    कोई ESP32 बोर्ड चुना नहीं गया है। स्टेप 3 की तरह इसे चुनें। अगर कोई ESP32 बोर्ड सूची में नहीं है,
    तो पहले Espressif टूलचेन जोड़ें।

## अगर आप Arduino IDE 1.8.19 पसंद करते हैं {: #if-you-prefer-arduino-ide-1-8-19 }

IDE 2 की जगह इसका उपयोग करें; वरना सीधे [Windows WSL2 इंस्टॉल करें](#install-windows-wsl2) पर जाएँ।

1. arduino.cc पर **Software** में, **Legacy IDE (1.8.X)** के नीचे, Windows (Win 7 and newer) के लिए
   **Arduino IDE 1.8.19** डाउनलोड करें। इसे इंस्टॉल और लॉन्च करें।
   ![Legacy IDE सेक्शन में Arduino IDE 1.8.19।](yt:IOQBNl0O_tI@2:56)
2. **File → Preferences** में वही Espressif URL **Additional Boards Manager URLs** में पेस्ट करें।
   **Tools → Board → Boards Manager** में `esp32` खोजें, **esp32 by Espressif Systems** का वर्शन
   **2.0.17** चुनें और **Install** पर क्लिक करें।

<div class="pair" markdown="1">
![IDE 1.8.19 में File → Preferences।](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17।](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. फ़र्मवेयर प्रोजेक्ट को `Documents\Arduino` में कॉपी करें, जैसा
   [रोबोट फ़र्मवेयर प्रोजेक्ट डाउनलोड करें](#download-the-robot-firmware-project) में बताया गया है। IDE 1.8.19
   में कॉपी किया गया `tools` फ़ोल्डर **Tools → ESP32 Sketch Data Upload** जोड़ देता है; प्लगइन वाला स्टेप छोड़ दें।
4. **File → Open** पर जाएँ और `Documents\Arduino\kaiaai-esp32` खोलें।
5. **Tools → Board → ESP32 Arduino** पर जाएँ और **ESP32 Dev Module** चुनें।
   ![ESP32 Dev Module चुनें।](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. **Verify** पर क्लिक करें। इसमें कुछ मिनट लग सकते हैं, और यह बिना एरर के पूरा होना चाहिए।
   ![Arduino IDE 1.8.19 में कंपाइल होता हुआ।](yt:IOQBNl0O_tI@4:16)

## Windows WSL2 इंस्टॉल करें {: #install-windows-wsl2 }

ROS2, जो सॉफ़्टवेयर रोबोट को कंट्रोल करता है, Linux पर चलता है। WSL2 (Windows Subsystem for Linux)
आपके Windows PC पर Linux चलाता है।

1. **Start** पर क्लिक करें, `cmd` टाइप करें, और **Command Prompt** पर **Run as administrator** चुनें।
   ![Command Prompt को administrator के रूप में चलाएँ।](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. यह कमांड चलाएँ और सफलता का संदेश आने तक इंतज़ार करें:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 इंस्टॉल हो गया; पूरा करने के लिए रीबूट करें।](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. अपना PC रीबूट करें।

!!! update "वीडियो रिकॉर्ड होने के बाद से"
    अगर WSL2 इंस्टॉल न हो, तो learn.microsoft.com पर Microsoft के WSL इंस्टॉलेशन और समस्या-निवारण
    निर्देशों का पालन करें। आखिरी उपाय के तौर पर Ubuntu को वर्चुअल मशीन में चलाएँ (परिशिष्ट A), हालाँकि
    मेरे अनुभव में इससे ROS2 धीमा (laggy) हो जाता है।

## Docker Desktop इंस्टॉल करें

Docker रोबोटिक्स सॉफ़्टवेयर का एक बड़ा संग्रह एक ही बार में इंस्टॉल करता और चलाता है।

1. docs.docker.com/desktop/install/windows-install/ पर जाएँ और
   **Docker Desktop for Windows - x86_64** डाउनलोड करें (आम Intel या AMD PC के लिए)।
   ![x86_64 इंस्टॉलर डाउनलोड करें।](yt:IOQBNl0O_tI@4:54)
2. `Docker Desktop Installer.exe` चलाएँ, **Add shortcut to desktop** चेक रहने दें और **OK** पर क्लिक करें।
3. **Installation succeeded** पर **Close and restart** पर क्लिक करें।
   ![Close and restart पर क्लिक करें।](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop निजी उपयोग के लिए मुफ़्त है; बड़ी कंपनियों में व्यावसायिक उपयोग के लिए पेड
    सब्सक्रिप्शन चाहिए।

## X सर्वर इंस्टॉल करें

X सर्वर Linux रोबोट सॉफ़्टवेयर का GUI, जैसे मैप व्यू, आपके Windows डेस्कटॉप पर दिखाता है। वीडियो में
VcXsrv इस्तेमाल हुआ है।

1. [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) पर जाएँ और
   **Download** पर क्लिक करें।
   ![SourceForge से VcXsrv डाउनलोड करें।](yt:IOQBNl0O_tI@5:34)
2. डिफ़ॉल्ट कंपोनेंट और फ़ोल्डर के साथ `vcxsrv` इंस्टॉलर चलाएँ।

## Docker Desktop और X सर्वर लॉन्च करें

1. डेस्कटॉप आइकन से **Docker Desktop** लॉन्च करें। किसी अकाउंट की ज़रूरत नहीं है: साइन-इन स्क्रीन
   और सर्वे पर **Skip** पर क्लिक करें। Docker Engine शुरू हो जाने के बाद विंडो बंद कर दें; इंजन चलता
   रहता है।

![Docker Engine शुरू हो रहा है।](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. अपने डेस्कटॉप से **XLaunch** लॉन्च करें। **Display settings** में **Display number** को `0`
   (शून्य) पर सेट करें, **Multiple windows** रहने दें और **Next** पर क्लिक करें। बाकी डिफ़ॉल्ट
   स्वीकार करें और **Finish** पर क्लिक करें।
   ![Display number को 0 पर सेट करें।](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    हर बार PC रीस्टार्ट होने के बाद, कोई भी रोबोट GUI शुरू करने से पहले X सर्वर लॉन्च करें। अगर RViz या
    कोई दूसरा ROS2 GUI `could not connect to display` दिखाए, तो X सर्वर नहीं चल रहा है।

## PowerShell इंस्टॉल करें

रोबोट की Docker कमांड आप PowerShell में टाइप करेंगे।

1. [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) पर जाएँ और
   **Releases** पर क्लिक करें।
   ![PowerShell की रिलीज़ खोलें।](yt:IOQBNl0O_tI@6:22)
2. सबसे नई रिलीज़ के **Assets** में `PowerShell-<version>-win-x64.exe` डाउनलोड करें (वीडियो में
   `PowerShell-7.5.0-win-x64.exe`)।
   ![win-x64.exe फ़ाइल डाउनलोड करें।](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. इंस्टॉलर चलाएँ।
4. **Start** पर क्लिक करें, `powershell` टाइप करें और **PowerShell 7 (x64)** लॉन्च करें। इसे टास्कबार पर पिन कर लें।
   ![PowerShell 7 (x64), पुराना Windows PowerShell नहीं।](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## रोबोट सॉफ़्टवेयर की इमेज डाउनलोड करें

1. पक्का करें कि Docker Desktop चल रहा है।
2. PowerShell में टाइप करें:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![PowerShell में docker pull।](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. इमेज बड़ी है। पूरा होने पर PowerShell
   `Status: Downloaded newer image for kaiaai/kaiaai:iron` दिखाता है।
   ![इमेज डाउनलोड हो गई।](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` `error during connect` के साथ फ़ेल होता है"
    इस तरह का एरर:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    का मतलब है कि Docker इंजन नहीं चल रहा। Docker Desktop लॉन्च करें, इंजन शुरू होने का इंतज़ार करें और फिर से कोशिश करें।

!!! update "वीडियो रिकॉर्ड होने के बाद से"
    ROS2 Jazzy इमेज, `kaiaai/kaiaai:jazzy`, भी उपलब्ध है। यह पुस्तक Iron इमेज,
    `kaiaai/kaiaai:iron`, का उपयोग करती है।

सॉफ़्टवेयर इंस्टॉल हो गया है। आगे, आप फ़र्मवेयर अपलोड करेंगे और रोबोट को चालू करेंगे।
