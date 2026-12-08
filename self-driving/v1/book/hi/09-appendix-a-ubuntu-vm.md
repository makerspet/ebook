# परिशिष्ट A. Windows पर वर्चुअल मशीन में Ubuntu चलाएँ

वीडियो (अंग्रेज़ी में): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "इसका उपयोग तभी करें जब WSL2 इंस्टॉल न हो"
    मैं इस तरीके की सलाह नहीं देता: मेरे अनुभव में वर्चुअल मशीन से ROS2 धीमा (laggy) हो जाता है। हो सके
    तो WSL2 का उपयोग करें।

यहाँ आप VMware Workstation Player से एक वर्चुअल मशीन (VM) बनाएँगे, जो निजी उपयोग के लिए मुफ़्त है, और
उसमें Ubuntu 22.04 इंस्टॉल करेंगे। फिर अध्याय 8 पर आगे बढ़ें और हर कमांड VM के अंदर चलाएँ। Arduino IDE
को VM में इंस्टॉल करने के बजाय आप उसे Windows पर ही रख सकते हैं (अध्याय 2)।

आपको लगभग 50 GB खाली डिस्क स्पेस और इतनी RAM चाहिए कि VM को कम से कम 4 GB दी जा सके; PC में 16 GB हो
तो आराम रहता है।

## VMware Workstation Player इंस्टॉल करें

1. Windows के लिए VMware Workstation इंस्टॉलर डाउनलोड करें। यह अब निजी, शैक्षिक और व्यावसायिक उपयोग के
   लिए मुफ़्त है, और इसके लिए लाइसेंस की (key) नहीं चाहिए। वीडियो में VMware Player 17.6.3 है।

    !!! tip "कहाँ से डाउनलोड करें"
        मेरा अनुभव TechSpot से डाउनलोड करने में अच्छा रहा है ("VMware Workstation TechSpot" सर्च
        करें)। आप इसे सीधे Broadcom से भी डाउनलोड कर सकते हैं, पर उसके लिए Broadcom अकाउंट चाहिए और मेरे
        अनुभव में यह झंझट भरा है।

2. इंस्टॉलर चलाएँ, लाइसेंस एग्रीमेंट स्वीकार करें और **Next** पर क्लिक करें।
3. **Custom Setup** पर डिफ़ॉल्ट फ़ोल्डर
   (`C:\Program Files (x86)\VMware\VMware Player\`) और **Add VMware Workstation console tools
   into system PATH** चेकबॉक्स वैसे ही रहने दें। **Next** पर क्लिक करें।

    ![Custom Setup पेज।](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. **User Experience Settings** पर अपडेट और Customer Experience के विकल्प चुनें और **Next** पर क्लिक करें।

5. शॉर्टकट रहने दें, **Next** पर क्लिक करें, फिर **Install** पर।

## Ubuntu 22.04 डाउनलोड करें

1. जब तक VMware इंस्टॉल हो रहा है, "Ubuntu 22.04 download" सर्च करके `releases.ubuntu.com/jammy/` पर
   जाएँ (रिकॉर्डिंग के समय 22.04.5 LTS)।
2. **Desktop image** के नीचे **64-bit PC (AMD64) desktop image** पर क्लिक करें। `.iso` कई गीगाबाइट की है।

![64-bit डेस्कटॉप इमेज डाउनलोड करें।](yt:q9uG86FcqVA@0:59)

!!! tip
    सबसे नई रिलीज़ नहीं, 22.04 डाउनलोड करें। रोबोट का ROS2 सॉफ़्टवेयर 22.04 के लिए सेट अप किया गया है।

## वर्चुअल मशीन बनाएँ

1. VMware Workstation Player लॉन्च करें और **Create a New Virtual Machine** पर क्लिक करें।

2. **Installer disc image file (iso)** चुनें, **Browse...** पर क्लिक करें और Ubuntu की `.iso` चुनें।
   VMware "Ubuntu 64-bit 22.04.5" पहचान लेता है और Easy Install इस्तेमाल करेगा। **Next** पर क्लिक करें।

    ![डाउनलोड की गई Ubuntu इमेज चुनें।](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. अपना पूरा नाम, Ubuntu यूज़र नेम और पासवर्ड डालें। **Next** पर क्लिक करें।

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. VM को नाम दें, जैसे `Ubuntu 22.04`, और **Location** को OneDrive से बाहर रखें, जैसे
   `C:\Users\<you>\VM\Ubuntu 22.04`। **Next** पर क्लिक करें।

    ![VM को नाम दें और उसे OneDrive से बाहर रखें।](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "VM की फ़ाइलें OneDrive से दूर रखें"
        डिफ़ॉल्ट लोकेशन `...\OneDrive\Documents\Virtual Machines\` है। OneDrive VM की विशाल और लगातार
        बदलती फ़ाइलों का बैकअप लेता रहेगा, जिससे आपका PC और नेटवर्क धीमा हो जाएगा।

5. **Specify Disk Capacity** पर मैं **Maximum disk size** को सुझाए गए 20 GB की जगह `50` GB रखता हूँ
   और **Store virtual disk as a single file** चुनता हूँ। फ़ाइल ज़रूरत के हिसाब से बढ़ती है। **Next** पर क्लिक करें।

    ![50 GB डिस्क, एक ही फ़ाइल।](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. **Ready to Create Virtual Machine** पर **Customize Hardware...** पर क्लिक करें।
7. **Memory** और **Processors** सेट करें। मेरे PC में 16 GB और 8 कोर हैं, इसलिए मैं VM को 8 GB (8192 MB)
   और 4 कोर देता हूँ। कम से कम 4 GB दें। **Close** पर क्लिक करें।

    ![8 GB मेमोरी और 4 प्रोसेसर कोर।](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. **Power on this virtual machine after creation** को चेक रहने दें और **Finish** पर क्लिक करें।

    ![सारांश: 50 GB डिस्क, 8192 MB मेमोरी, 4 CPU कोर।](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## VM में Ubuntu इंस्टॉल करें

VM Ubuntu इंस्टॉलर में बूट होती है।

1. अपना कीबोर्ड लेआउट चुनें और **Continue** पर क्लिक करें।
2. इंस्टॉलर के निर्देशों का पालन करें। इसकी डिफ़ॉल्ट सेटिंग्स काम करती हैं; यह जिस डिस्क को मिटाता है, वह
   VM की वर्चुअल डिस्क है, आपकी Windows ड्राइव नहीं।
3. जब **Installation Complete** दिखे, तो **Restart Now** पर क्लिक करें, फिर लॉग इन करें।

!!! warning
    अगर Ubuntu 24.04 पर अपग्रेड करने का सुझाव दे, तो मना कर दें। इस पुस्तक के रोबोट सॉफ़्टवेयर को 22.04
    चाहिए।

## गैर-ज़रूरी हार्डवेयर हटाएँ और नेटवर्किंग सेट अप करें

1. VM बंद करें: सिस्टम मेन्यू (ऊपर दाएँ) > **Power Off / Log Out** > **Power Off...**।
2. अगर VMware **Removable Devices** का संकेत दिखाए, तो **OK** पर क्लिक करें। हर USB डिवाइस या तो
   Windows से जुड़ता है या VM से, दोनों से नहीं।

3. VMware Workstation Player में अपनी `Ubuntu 22.04` VM पर राइट-क्लिक करें और **Settings...** चुनें।

    ![VM की सेटिंग्स खोलें।](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Easy Install से बची चीज़ें चुनकर **Remove** करें: दोनों **CD/DVD (SATA)** ड्राइव (Ubuntu की
   `.iso` और `autoinst.iso`) और **Floppy** (`autoinst.flp`)।

    ![CD/DVD ड्राइव और फ़्लॉपी हटाएँ।](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. VM को अपने लोकल नेटवर्क से पहुँचने लायक बनाने के लिए **Network Adapter** चुनें और **Network
   connection** को **NAT** से बदलकर **Bridged: Connected directly to the physical network** करें।
   **Replicate physical network connection state** को चेक रहने दें।

    ![नेटवर्क कनेक्शन को Bridged पर सेट करें।](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Bridged क्यों?"
        NAT में VM आपके PC के IP एड्रेस के पीछे छिपी रहती है। Bridged उसे आपके नेटवर्क पर अपना अलग
        एड्रेस देता है, एक अलग कंप्यूटर की तरह।

6. **Configure Adapters** पर क्लिक करें और सिर्फ़ वह फ़िज़िकल एडैप्टर चेक करें जिसका आप उपयोग करते हैं।
   मेरा PC Wi-Fi पर है, इसलिए मैं सिर्फ़ **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC** रखता हूँ।
   आपके नाम अलग होंगे। **OK** पर क्लिक करें।

    ![सिर्फ़ Wi-Fi एडैप्टर से ब्रिज करें।](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. **OK** पर क्लिक करें और VM लॉन्च करें।

## रोबोट सॉफ़्टवेयर इंस्टॉल करें और USB डिवाइस जोड़ें

Arduino, Docker और ROS2 इंस्टॉल करने के लिए अध्याय 8 पर आगे बढ़ें, और हर कमांड VM के अंदर चलाएँ।

जब आप कोई USB डिवाइस प्लग इन करते हैं, जैसे रोबोट का ESP32 बोर्ड, तो VMware पूछता है कि उसे Windows
(होस्ट) से जोड़ना है या VM से।

![ESP32 के CP2102 USB-to-UART ब्रिज को होस्ट या VM से जोड़ें।](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- अगर Arduino IDE Windows पर चलता है, तो **Connect to the host** चुनें।
- अगर Arduino IDE VM में चलता है, तो **Connect to a virtual machine** (`Ubuntu 22.04`) चुनें।

जब तक आप पक्का न हों, **Remember my choice and do not ask again** को चेक न करें।
