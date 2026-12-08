# 8. Windows yerine Ubuntu PC kullanın

Video (İngilizce): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Bu bölüm, Bölüm 2 ve 3'ü **Ubuntu 22.04** çalıştıran bir PC'de tekrarlar. Farklar şunlar:
kullanıcınıza seri portlara erişim izni verirsiniz, ESP32 yükleyicisinin ihtiyaç duyduğu iki Python
parçasını kurarsınız, Docker Desktop yerine Docker Engine kullanırsınız ve bir X sunucusu çalıştırmak
yerine X11 ekranınızı konteynerle paylaşırsınız. Windows'takiyle aynı olan adımlar kısa tutuldu ve
Bölüm 3'e yönlendirir.

Yaklaşık bir saat ayırın, artı Docker imajının indirme süresi. Monte edilmiş robota, ESP32 için bir
USB kablosuna ve 2.4 GHz bir WiFi ağına ihtiyacınız var.

![Ubuntu 22.04'te yazılım kurulumu ve ilk çalıştırma.](yt:fHPyjVdTNg4@0:21)

## Arduino IDE 1.8.19'u kurun

1. arduino.cc'de **Software**'e tıklayın, **Legacy IDE (1.8.X)** bölümüne inin ve **Linux 64 bits**
   için **Arduino IDE 1.8.19**'u indirin. (**Just download** bağış adımını atlar.)

   ![64-bit Linux için Legacy IDE 1.8.19'u indirin.](yt:fHPyjVdTNg4@0:38)

2. Bir terminal açın: **Apps** ızgarasına tıklayın, `terminal` yazın, Terminal simgesine sağ tıklayın
   ve **Add to Favorites**'i (sık kullanılanlara ekle) seçin.
3. Arşivi açın (dosya adlarını tamamlamak için **Tab**'a basın):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Arduino arşivi açılıyor.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Kurulum betiğini çalıştırın. Sistem geneline kurduğu için parolanızı ister:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Kurulum betiği "done!" ile biter.](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. **Apps**'te **Arduino IDE**'yi sık kullanılanlara ekleyin ve başlatın.

## ESP32 araç zincirini ekleyin

Bölüm 3'teki gibi.

1. **File → Preferences**'ta şunu **Additional Boards Manager URLs** alanına yapıştırın:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Espressif kart URL'si ekleniyor.](yt:fHPyjVdTNg4@1:58)

2. **Tools → Board → Boards Manager**'da (kart yöneticisi) **Type**'ı **Contributed** yapın,
   **esp32 by Espressif Systems**'i bulun, **2.0.17**'yi seçin ve **Install**'a tıklayın.

   ![esp32 sürüm 2.0.17'yi kurun.](yt:fHPyjVdTNg4@2:12)

3. **Tools → Board → ESP32 Arduino → ESP32 Dev Module**'ü seçin.

   ![ESP32 Dev Module'ü seçin.](yt:fHPyjVdTNg4@2:25)

!!! update "Video çekildiğinden beri"
    ESP32 kart paketi **2.0.17**'de kalın. 2.0.15'te HardwareSerial bozuk: firmware derlenir ama
    LiDAR veri döndürmez. 3.x ise firmware'in ihtiyaç duyduğu `ledcAttachPin`/`ledcSetup`
    fonksiyonlarını kaldırdı.

## Seri portlara erişim izni alın ve pyserial'ı kurun

Ubuntu'da seri portları yalnızca `dialout` grubunun üyeleri açabilir ve ESP32 yükleyicisi
(`esptool.py`) iki Python düzeltmesine ihtiyaç duyar.

1. Kullanıcınızı `dialout` grubuna ekleyin (videoda `YOUR_USERNAME`, `ilia`'dır):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. Grup üyeliğinin geçerli olması için **PC'nizi yeniden başlatın**.

3. pip'i ve Python seri port kütüphanesini kurun:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial kuruldu.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   `pyserial-miniterm` ve `pyserial-ports`'un PATH'te olmadığı uyarısını görmezden gelin; Arduino
   IDE bunları kullanmaz.

!!! tip "Yükleme \"No module named 'serial'\" hatasıyla başarısız oluyor"
    pyserial olmadan yükleme `ModuleNotFoundError: No module named 'serial'` ve
    `Error compiling for board ESP32 Dev Module.` ile biter. Yukarıdaki iki komutu çalıştırın ve
    yeniden yükleyin.

## Firmware'i indirin ve sketchbook'a kopyalayın

1. [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) sayfasında **Releases**'e
   tıklayın, en son sürümün altındaki **Assets**'i açın ve **Source code (tar.gz)**'yi indirin.

   ![En son firmware sürümünü indirin.](yt:fHPyjVdTNg4@3:21)

2. Arşivi açın ve içeriğini sketchbook'unuza, `~/Arduino` klasörüne kopyalayın. Videoda 0.8.4
   sürümü kullanılıyor; siz kendi dosyanızın sürüm numarasını kullanın:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls`; `kaiaai-esp32` (sketch), `libraries`, `LICENSE`, `README.md` ve `tools` öğelerini
   listelemelidir. `tools`, **ESP32 Sketch Data Upload** için **ESP32FS** eklentisini içerir; bu
   yüzden Windows'takinin aksine ayrı bir SPIFFS eklentisi kurmazsınız.

3. ESP32 yükleme araçları `python` komutunu çağırır, ama Ubuntu 22.04'te yalnızca `python3` var.
   İkisini bağlayın:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware kopyalandı ve python bağlantısı oluşturuldu.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists`, bağlantının zaten var
    olduğu anlamına gelir (örneğin `python-is-python3` paketinden); bu adımı atlayın.

## Firmware'i yükleyin

1. Yeni kütüphaneleri ve ESP32FS'i tanıması için Arduino IDE'yi yeniden başlatın.
2. `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` dosyasını açın (**File → Open**).
3. Robotu takmadan **önce**, **Tools → Port**'taki portları not edin. Benim PC'mde yalnızca
   yerleşik bir seri port olan `/dev/ttyS0` var.

   ![Takmadan önce yalnızca /dev/ttyS0 listeleniyor.](yt:fHPyjVdTNg4@4:23)

4. Robotun açma/kapama anahtarı **OFF** (kapalı) konumdayken ESP32'yi takın.
5. **Tools → Port**'ta yeni portu seçin; genellikle `/dev/ttyUSB0`.

   ![/dev/ttyUSB0'ı seçin.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Ya da takmadan önce ve sonra `ls /dev/ttyUSB*` çalıştırın; yeni çıkan giriş robotunuzdur.

6. **Upload**'a tıklayın. Çıktıda `Connecting....` görününce **BOOT**'u 3–5 saniye basılı tutun.

   ![IDE bağlanırken BOOT'u 3–5 saniye basılı tutun.](yt:fHPyjVdTNg4@4:50)

## Yapılandırma verilerini yükleyin

Sketch'in `data` klasörü, kartın ESP32 pinlerini ve robotun özelliklerini (taban ve tekerlek çapı,
tekerlekler arası mesafe, motor tipi, enkoder darbeleri ve daha fazlası) tanımlayan YAML dosyalarını
içerir.

1. **Ctrl+K**'ya basın (**Sketch → Show Sketch Folder**) ve `data` klasörünü açın.
2. Kartınıza ve robotunuza uygun YAML dosyasını bırakın, diğer `config*.yaml` dosyalarını silin.
   BLD-120MM-PACK (Mini gövde, BDC-30P kart) için `config_mini_bdc_30p.yaml` dosyasını bırakın.

   ![config_mini_bdc_30p.yaml dosyasını bırakın.](yt:fHPyjVdTNg4@5:12)

3. Adını `config.yaml` olarak değiştirin.

   ![Adını config.yaml olarak değiştirin.](yt:fHPyjVdTNg4@5:22)

4. ESP32'yi çıkarıp yeniden takın.
5. **Tools → ESP32 Sketch Data Upload**'u seçin ve bağlanırken **BOOT**'u 3–5 saniye basılı tutun.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Bittiğinde ESP32'yi çıkarıp yeniden takın.

!!! update "Ubuntu'da SPIFFS yüklemesi başarısız oluyor"
    Ubuntu SPIFFS eklentisi bazen imajı oluşturur (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    ve ardından yüklemeyi denemeden `SPIFFS Upload failed!` yazar. Böyle olursa verileri bir kez bir
    Windows PC'den yükleyin (Bölüm 3), sonra Ubuntu'yu kullanmaya devam edin.

## Robotun WiFi ayarlarını yapın

1. **Tools → Serial Monitor**'ü (seri monitör) **115200** baud'da açın. Firmware sürümünü,
   `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` ve
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` satırlarını görmelisiniz.
2. PC'nizin IP adresini kopyalayın (büyük `I`'ya dikkat edin):

    ```bash
    hostname -I
    ```

   ![WiFi kurulumu hazır (üstte); PC'nin IP adresi (altta).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Birden fazla adres yazdırırsa (biri Docker'ın olabilir), ev ağınızınkini kullanın, örneğin
        `192.168.1.x`.

3. PC'nizi **KAIA.AI** WiFi ağına bağlayın.
4. `http://192.168.4.1` adresine gidin, 2.4 GHz ağınızın adını **SSID 2.4GHz** alanına, parolasını
   **WiFi Password** alanına girin, PC'nizin IP'sini **Local PC IPv4** alanına yapıştırın ve
   **Connect**'e tıklayın.

   ![Kaia.ai Robot Configurator sayfası.](yt:fHPyjVdTNg4@6:51)

5. PC'nizi yeniden yerel WiFi ağınıza bağlayın.
6. Serial Monitor'de robot `Connecting to WiFi ...` yazar; takılı kalırsa **EN** (reset) düğmesine
   basın. Bağlandığında `/network.yaml` dosyasını yükler, kart ve LiDAR modelini yazdırır ve PC'nizin
   IP'siyle `Connecting to Micro-ROS agent 192.168.1.139 ...` satırını tekrarlar. Bu beklenen bir
   durum: ROS2 henüz çalışmıyor.

   ![Robot WiFi ağınıza katılıyor.](yt:fHPyjVdTNg4@7:28)

## Docker Engine'i kurun

1. Docker'ın [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/) sayfasını açın.
2. **Install using the apt repository** başlığı altında 1. adımı (*Set up Docker's apt repository*)
   kopyalayın ve terminalinizde çalıştırın. Docker bu adımı güncellediği için onların sayfasından
   kopyalayın.

   ![Docker'ın sayfasından 1. adımı kopyalayın.](yt:fHPyjVdTNg4@7:51)

3. 2. adımı (*Install the Docker packages*) çalıştırın. Video çekildiğinde şuydu:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Docker paketleri kuruluyor.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Test edin; **Hello from Docker!** görmelisiniz:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker kuruldu.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Buradaki her `docker` komutu `sudo` ile başlar. `sudo`'dan kurtulmak için Docker'ın
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/)
    sayfasına bakın.

## Robot yazılımı imajını indirin

1. [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) sayfasını **Launch ROS2/Kaia.ai
   (Docker only)** bölümünde açık tutun; oradaki `# Ubuntu` satırları aşağıdaki komutlardır.
2. İmajı çekin (birkaç gigabayt):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![kaiaai/kaiaai:iron çekiliyor.](yt:fHPyjVdTNg4@8:54)

## Terminator'ı kurun

**Terminator**, tek bir pencereyi ihtiyaç duyacağınız üç dört terminale böler.

1. Kurun:

    ```bash
    sudo apt install terminator
    ```

   ![Terminator kuruluyor.](yt:fHPyjVdTNg4@9:13)

2. **Terminator**'ı sık kullanılanlara ekleyin ve başlatın.
3. İki panele bölmek için **Ctrl+Shift+O**'ya basın (ya da sağ tıklayıp **Split Horizontally**'yi
   seçin).

   ![Ctrl+Shift+O pencereyi böler.](yt:fHPyjVdTNg4@9:37)

## Robot yazılımını başlatın

1. **Üst** panelde konteyneri başlatın (Bölüm 3'teki `docker run` komutunun Ubuntu sürümü):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Windows'takiyle karşılaştırıldığında:

   - `-v ~/maps:/root/maps`, haritaları `c:\maps` yerine `~/maps` klasöründe saklar.
   - `-p 8888:8888/udp`, robotun micro-ROS agent portudur; `-p 4430:4430/tcp`, Windows'taki ile aynı
     ek porttur.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` ile `/tmp/.X11-unix` ve `${XAUTHORITY}` volume'ları
     RViz'in masaüstünüzde çizim yapmasını sağlar; bu yüzden X sunucusu gerekmez.

2. **Alt** panelde konteynerde ikinci bir terminal açın:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Her iki panel de konteyner isteminde, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Robotu ilk kez çalıştırın

Buradan sonra her şey Bölüm 3'teki gibi çalışır.

1. Üst panelde ilk çalıştırmayı başlatın:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![micro-ROS agent 8888 portunda başlıyor.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. USB kablosunu çıkarın, çıkardıysanız LiDAR'ı yerine takın ve robotu **ON** (açık) konumuna getirin.

3. Robot bağlanır, üst panel telemetri yazdırır ve LiDAR döner.

   ![Robot bağlanınca LiDAR dönüyor.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Ara sıra görülen `1 message(s) lost` ve `RESULT_CRC_ERROR` satırları kaybolan WiFi
        paketleridir ve zararsızdır. Sürekli akıyorlarsa ya da RViz takılıyorsa Ek B'deki "Sık CRC
        hataları" başlığına bakın.

4. Alt panelde teleoperasyonu (klavyeyle sürüş) başlatın:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** ileri sürer, **x** geri gider, **a** ve **d** sola ve sağa döner, **space** (boşluk) durdurur.

   ![Alt panelde teleop.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Robotu görselleştirin

1. Üst panele sağ tıklayın, **Split Horizontally**'yi seçin ve bir konteyner terminali daha açın:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Görselleştirmeyi başlatın:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Üç panel: ilk çalıştırma, monitör ve teleop.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz, LiDAR taramasını ve kırmızı bir yön okunu gösterir. Teleop panelinden sürün ve taramanın
   hareketini izleyin.

   ![d, a ve space ile sürerken RViz.](yt:fHPyjVdTNg4@11:44)

## Kapatın

1. RViz'i kapatın.
2. Her panelde **Ctrl+C**'ye basın.
3. Üst panelde `exit` yazın. `--rm` konteyneri kaldırır ve diğer terminalleri sonlandırır.
   Terminator'ı kapatın.

   ![Her panelde Ctrl+C, ardından üst panelde exit.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Bir dahaki sefere konteyneri başlatmanız, `physical.launch.py`'yi çalıştırmanız ve robotu açmanız
yeterli. Sonraki bölümlerde Windows'taki `docker run` gösterilen her yerde bu bölümdeki
`sudo docker run` komutunu kullanın.

!!! tip "Ubuntu'da haritalama"
    Konteynerde `/root/maps` klasörüne kaydedilen haritalar PC'nizde `~/maps` klasörüne düşer.
    Simülasyon için `-p 4430:4430/tcp`'yi çıkarın:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternatifler

**Docker'sız ROS2.** Ubuntu 22.04'te ROS2 Iron'u ve Kaia.ai paketlerini
[github.com/kaiaai/install](https://github.com/kaiaai/install) adresindeki iki betikle kurun.
Betikleri normal kullanıcınızla çalıştırın; `sudo` gerektiğinde parolanızı isterler:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Bu bölümde `sudo docker exec -it makerspet bash` çalıştırılan her yerde bunun yerine sıradan bir
terminal açın.

**ROS2 Jazzy.** Jazzy imajı, `kaiaai/kaiaai:jazzy`, Linux'ta `start_jazzy.sh` ile başlar:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Docker'sız, Ubuntu 24.04'te:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Jazzy imajı: --net=host kullandığınızda --ipc=host da ekleyin"
    Jazzy imajı ROS2 mesajlarını paylaşımlı bellek üzerinden iletir ve `start_jazzy.sh`,
    `--net=host` kullanır. `--net=host` içeren kendi `docker run` komutunuza `--ipc=host` ekleyin.
    Bu olmadan konteynerin dışındaki ROS2 node'ları (PC'nizde ya da başka bir `--net=host`
    konteynerinde) onun topic'lerini görür ama hiç mesaj almaz. Konteynerin içindeki node'lar ve
    robot her iki durumda da çalışır.

**Raspberry Pi ve diğer ARM64 kartlar.** Docker imajı yalnızca x86-64 içindir. Pi'ye Ubuntu 22.04
kurun ve yukarıdaki iki Iron betiğini çalıştırın (ya da resmi ROS2 Iron Ubuntu .deb talimatlarını
izleyin). Jazzy için Ubuntu 24.04'ü ve iki Jazzy betiğini kullanın.

**Windows'ta sanal makinede Ubuntu.** WSL2 çalışmazsa bu bölümü bir Ubuntu 22.04 sanal makinesinde
izleyebilirsiniz. Önermiyorum: benim deneyimime göre sanal makine ROS2'yi yavaşlatıyor. Firmware'i
Windows'tan da yükleyebilir (Bölüm 3) ve sanal makinede yalnızca ROS2'yi çalıştırabilirsiniz.
