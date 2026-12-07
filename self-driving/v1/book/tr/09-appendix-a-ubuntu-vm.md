# Ek A. Ubuntu'yu Windows'ta sanal makinede çalıştırın

Video (İngilizce): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Bunu yalnızca WSL2 kurulmuyorsa kullanın"
    Bu yöntemi önermiyorum: benim deneyimime göre sanal makine ROS2'yi yavaşlatıyor. Yapabiliyorsanız
    WSL2 kullanın.

Burada kişisel kullanım için ücretsiz olan VMware Workstation Player ile bir sanal makine (VM)
oluşturacak ve içine Ubuntu 22.04 kuracaksınız. Ardından her komutu sanal makinenin içinde
çalıştırarak Bölüm 8 ile devam edin. Arduino IDE'yi sanal makineye kurmak yerine Windows'ta
tutabilirsiniz (Bölüm 2).

Yaklaşık 50 GB boş disk alanına ve sanal makineye en az 4 GB verecek kadar RAM'e ihtiyacınız var;
PC'de 16 GB rahat eder.

## VMware Workstation Player'ı kurun

1. Windows için VMware Workstation yükleyicisini indirin. Artık kişisel, eğitim ve ticari kullanım
   için lisans anahtarı olmadan ücretsiz. Videoda VMware Player 17.6.3 kullanılıyor.

    !!! tip "Nereden indirmeli"
        TechSpot'tan indirirken iyi bir deneyim yaşadım ("VMware Workstation TechSpot" diye
        aratın). Doğrudan Broadcom'dan da indirebilirsiniz, ama bunun için bir Broadcom hesabı
        gerekir ve benim deneyimime göre zahmetlidir.

2. Yükleyiciyi çalıştırın, lisans sözleşmesini kabul edin ve **Next**'e tıklayın.
3. **Custom Setup** sayfasında varsayılan klasörü
   (`C:\Program Files (x86)\VMware\VMware Player\`) ve **Add VMware Workstation console tools
   into system PATH** onay kutusunu olduğu gibi bırakın. **Next**'e tıklayın.

    ![Custom Setup sayfası.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. **User Experience Settings** sayfasında güncelleme ve Customer Experience seçeneklerinizi
   belirleyin ve **Next**'e tıklayın.

5. Kısayolları bırakın, **Next**'e, ardından **Install**'a tıklayın.

## Ubuntu 22.04'ü indirin

1. VMware kurulurken `releases.ubuntu.com/jammy/` sayfasına ulaşmak için "Ubuntu 22.04 download"
   diye aratın (kayıt sırasında 22.04.5 LTS).
2. **Desktop image** altında **64-bit PC (AMD64) desktop image**'a tıklayın. `.iso` dosyası birkaç
   gigabayttır.

![64-bit masaüstü imajını indirin.](yt:q9uG86FcqVA@0:59)

!!! tip
    En yeni sürümü değil, 22.04'ü indirin. Robotun ROS2 yazılımı 22.04 için ayarlanmıştır.

## Sanal makineyi oluşturun

1. VMware Workstation Player'ı başlatın ve **Create a New Virtual Machine**'e tıklayın.

2. **Installer disc image file (iso)** seçeneğini seçin, **Browse...**'a tıklayın ve Ubuntu `.iso`
   dosyasını seçin. VMware "Ubuntu 64-bit 22.04.5" sürümünü algılar ve Easy Install kullanır.
   **Next**'e tıklayın.

    ![İndirilen Ubuntu imajını seçin.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Tam adınızı, Ubuntu kullanıcı adınızı ve parolanızı girin. **Next**'e tıklayın.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Sanal makineye bir ad verin, örneğin `Ubuntu 22.04`, ve **Location**'ı OneDrive dışında bir yere
   ayarlayın, örneğin `C:\Users\<you>\VM\Ubuntu 22.04`. **Next**'e tıklayın.

    ![Sanal makineye ad verin ve OneDrive dışında saklayın.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Sanal makine dosyalarını OneDrive'dan uzak tutun"
        Varsayılan konum `...\OneDrive\Documents\Virtual Machines\` klasörüdür. OneDrive bu büyük ve
        sürekli değişen sanal makine dosyalarını durmadan yedekler; PC'nizi ve ağınızı yavaşlatır.

5. **Specify Disk Capacity** sayfasında **Maximum disk size**'ı önerilen 20 GB yerine `50` GB'a
   ayarlıyorum ve **Store virtual disk as a single file**'ı seçiyorum. Dosya gerektikçe büyür.
   **Next**'e tıklayın.

    ![50 GB disk, tek dosya.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. **Ready to Create Virtual Machine** sayfasında **Customize Hardware...**'a tıklayın.
7. **Memory** ve **Processors** değerlerini ayarlayın. PC'mde 16 GB ve 8 çekirdek var, bu yüzden
   sanal makineye 8 GB (8192 MB) ve 4 çekirdek veriyorum. En az 4 GB kullanın. **Close**'a tıklayın.

    ![8 GB bellek ve 4 işlemci çekirdeği.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. **Power on this virtual machine after creation** işaretli kalsın ve **Finish**'e tıklayın.

    ![Özet: 50 GB disk, 8192 MB bellek, 4 CPU çekirdeği.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Ubuntu'yu sanal makineye kurun

Sanal makine Ubuntu yükleyicisiyle açılır.

1. Klavye düzeninizi seçin ve **Continue**'ya tıklayın.
2. Yükleyicinin adımlarını izleyin. Varsayılanları işe yarar; sildiği disk, Windows sürücünüz değil,
   sanal makinenin sanal diskidir.
3. **Installation Complete** göründüğünde **Restart Now**'a tıklayın, ardından oturum açın.

!!! warning
    Ubuntu 24.04'e yükseltmeyi önerirse reddedin. Bu kitaptaki robot yazılımı 22.04 gerektirir.

## Gereksiz donanımı kaldırın ve ağı ayarlayın

1. Sanal makineyi kapatın: sistem menüsü (sağ üst) > **Power Off / Log Out** > **Power Off...**.
2. VMware bir **Removable Devices** ipucu gösterirse **OK**'e tıklayın. Her USB aygıtı ya
   Windows'a ya da sanal makineye bağlanır, ikisine birden değil.

3. VMware Workstation Player'da `Ubuntu 22.04` sanal makinenize sağ tıklayın ve **Settings...**'i
   seçin.

    ![Sanal makine ayarlarını açın.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Easy Install'dan kalanları seçip **Remove** ile kaldırın: her iki **CD/DVD (SATA)** sürücüsü
   (Ubuntu `.iso` ve `autoinst.iso`) ve **Floppy** (`autoinst.flp`).

    ![CD/DVD sürücülerini ve disketi kaldırın.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Sanal makineye yerel ağınızdan erişilebilmesi için **Network Adapter**'ı seçin ve
   **Network connection**'ı **NAT**'tan **Bridged: Connected directly to the physical network**'e
   değiştirin. **Replicate physical network connection state** işaretli kalsın.

    ![Ağ bağlantısını Bridged olarak ayarlayın.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Neden bridged?"
        NAT'ta sanal makine PC'nizin IP adresinin arkasına gizlenir. Bridged ise ona ağınızda,
        ayrı bir bilgisayar gibi kendi adresini verir.

6. **Configure Adapters**'a tıklayın ve yalnızca kullandığınız fiziksel adaptörü işaretleyin. PC'm
   Wi-Fi'da olduğu için yalnızca **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**'i bırakıyorum.
   Sizdeki adlar farklı olacaktır. **OK**'e tıklayın.

    ![Yalnızca Wi-Fi adaptörüne köprüleyin.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. **OK**'e tıklayın ve sanal makineyi başlatın.

## Robot yazılımını kurun ve USB aygıtlarını bağlayın

Arduino, Docker ve ROS2'yi kurmak için her komutu sanal makinenin içinde çalıştırarak Bölüm 8 ile
devam edin.

Robotun ESP32 kartı gibi bir USB aygıtı taktığınızda VMware, onu Windows'a (ana bilgisayar) mı yoksa
sanal makineye mi bağlayacağını sorar.

![ESP32'nin CP2102 USB-UART köprüsünü ana bilgisayara veya sanal makineye bağlayın.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- Arduino IDE Windows'ta çalışıyorsa **Connect to the host**'u seçin.
- Arduino IDE sanal makinede çalışıyorsa **Connect to a virtual machine**'i (`Ubuntu 22.04`) seçin.

Emin olana kadar **Remember my choice and do not ask again**'i işaretlemeyin.
