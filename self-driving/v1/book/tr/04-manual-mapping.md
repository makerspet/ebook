# 4. Robotu sürerek evinizin haritasını çıkarın

Video (İngilizce): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

Bu bölümde, ROS2 robotun LiDAR taramalarından bir harita oluştururken robotu PC klavyesinden
evinizin içinde sürecek, ardından haritayı PC'nize kaydedeceksiniz. Bir sonraki bölümde robot bu
haritayı kullanarak kendi başına gidecek.

Robotun monte edilmiş, programlanmış ve bağlanmış olması (Bölüm 1–3), ayrıca Windows PC'nizde
Docker Desktop, VcXsrv ve PowerShell gerekir. Bir veya iki odanın haritasını çıkarmak yaklaşık
15–30 dakika sürer.

![Robot, LiDAR'ıyla odaların haritasını çıkarır, sonra bu haritayı kullanarak kendi başına gider.](yt:7uo4BGxWHCA@0:05)

## Ortamı hazırlayın

LiDAR, lazerinin yüksekliğinde yalnızca ince, yatay bir dilim görür; bu yüzden bazı şeyler ona
görünmezdir.

!!! update "Video çekildiğinden beri"
    - LiDAR'ın algılayamadığı nesnelerin önünü örneğin kartonla kapatın: siyah (yansıtmayan),
      şeffaf, lazer düzlemine ulaşamayacak kadar alçak, çok ince veya seyrek (ince örgü), yakın
      kızılötesi ışıkla parlak aydınlatılmış (güneş ışığı, akkor ampuller) nesneler ve aynalar ya
      da çok yansıtıcı nesneler.
    - Robot kalın halının veya yaklaşık 5 mm'den (1/5″) yüksek eşiklerin üzerinden geçemez.
    - Haritalama sırasında ortamı sabit tutun; örneğin kapıları açıp kapatmayın.
    - Ortamı toparlayın ve engeller arasında bolca boşluk bırakın.
    - Eğimli rampaların önünü kapatın. Rampa lazer düzlemini eğer ve haritayı bozar.

## Robot yazılımını başlatın

1. Docker Desktop'ın çalıştığından emin olun.

2. RViz'in penceresini açabilmesi için gereken X sunucusunu başlatın: XLaunch'ı çalıştırın,
   **Multiple windows** seçeneğini koruyun, **Display number** değerini `0` yapın, kalan
   adımlarda **Next**'e ve sonunda **Finish**'e tıklayın. Simgesi sistem tepsisinde görünür.

    ![XLaunch'ta Display number değerini sıfır yapın.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Windows PowerShell'i açın.
4. PowerShell penceresine tıklayın ve yatay olarak bölmek için **Alt+Shift+-** tuşlarına basın.
   Üst, orta ve alt olmak üzere üç paneliniz olana kadar tekrarlayın.

5. **Üst** pencerede robot yazılımını başlatın:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Bölüm 3'tekine göre bu komut `-v c:\maps:/root/maps` ekler; bu, Windows'taki `C:\maps`
    klasörünü konteynerdeki `/root/maps` (`~/maps`) ile paylaşır. Bu olmadan `--rm`, konteyner
    kapandığında haritanızı silerdi.

    ![Docker imajını maps klasörü paylaşılmış olarak başlatın.](yt:7uo4BGxWHCA@1:23)

6. **Orta** ve **alt** pencerelerde aynı konteynerde terminal açın:

    ```
    docker exec -it makerspet bash
    ```

    Her biri bir `root@...:/ros_ws#` istemi gösterir.

    ![docker exec ile iki terminal daha açın.](yt:7uo4BGxWHCA@1:30)

7. Komutları kopyalayıp yapıştırmak için başlangıç mesajındaki `https://github.com/kaiaai/kaiaai`
   bağlantısına tıklayın ve **Command cheat sheets** › **Operate a physical robot** kısmına
   kaydırın.

    ![Fiziksel robot için komut kopya kâğıdı.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Robotu ilk kez çalıştırın

1. **Üst** pencerede ROS2'yi ve robotun bağlandığı micro-ROS agent'ı başlatın:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Üst pencerede ROS2'yi ve micro-ROS'u başlatın.](yt:7uo4BGxWHCA@1:52)

2. Robotu açın ve yere koyun.

    <div class="pair" markdown="1">
    ![Açma/kapama anahtarını açın.](yt:7uo4BGxWHCA@1:58)
    ![Robotu yere koyun.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Robot bağlandığında üst pencere, LiDAR modeli de dahil olmak üzere robotun mesajlarını yazdırır.

    ![Robot bağlandı.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    WiFi üzerinden ara sıra görülen `message(s) lost` ve `RESULT_CRC_ERROR` satırları normaldir.
    Bunları seyrek tutmak için robota güçlü bir WiFi sinyali sağlayın ve robot çalışırken ağı sakin
    tutun: örneğin aynı WiFi'daki başka bir PC'de veya telefonda video izlemeyin.

## Teleoperasyonu ve haritalamayı başlatın

1. **Alt** pencerede klavyeyle teleoperasyonu başlatın:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Alt pencerede teleoperasyonu başlatın.](yt:7uo4BGxWHCA@2:15)

2. **Orta** pencerede Nav2'yi SLAM (simultaneous localization and mapping, eşzamanlı konum
   belirleme ve haritalama) ve RViz ile başlatın:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Orta pencerede haritalamayı başlatın.](yt:7uo4BGxWHCA@2:27)

3. RViz birkaç saniye sonra açılır ve haritanın oluşmaya başladığını gösterir.

    ![Harita robotun çevresinde oluşmaya başlar.](yt:7uo4BGxWHCA@2:38)

!!! note
    Komut başvurusu, "Create a map while driving manually" başlığı altında
    `ros2 launch kaiaai_bringup cartographer.launch.py` komutunu da listeler. Video
    `navigation.launch.py slam:=True` kullanır.

## Robotu dolaştırın ve evinizin haritasını çıkarın

1. Tuş basışlarınızı alması için **alt** pencereye tıklayın.
2. Robotu sürün:

    | Tuş | İşlev |
    |---|---|
    | `w` / `x` | doğrusal (ileri) hızı artır / azalt |
    | `a` / `d` | açısal (dönüş) hızı artır / azalt |
    | `s` | düz git |
    | `CAPS` | büyük adım |
    | `Space` | zorla durdur |
    | `CTRL-C` | çık |

    Tuşlar hızı adım adım değiştirir; robot, siz hızı değiştirene veya `Space`'e basana kadar
    hareket etmeye devam eder.

    ![Teleoperasyon tuşları.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Olabildiğince yavaş sürün. Video 0.05 m/s ve 0.2 rad/s kullanır; bu, durur hâldeyken bir veya
   iki tuş basışıdır.

    ![Daha iyi bir harita için yavaş sürün.](yt:7uo4BGxWHCA@2:53)

4. Haritada boşluk kalmayana kadar her odayı dolaşın, duvarları takip edin ve mobilyaların
   çevresinden dolanın.

    ![Robot keşfettikçe harita büyür (16× hız).](yt:7uo4BGxWHCA@3:10)

!!! update "Video çekildiğinden beri"
    **Harita eğri veya bozuk mu?** Yavaş sürün ve yavaş dönün; hızlı hareket SLAM'i fena hâlde
    eğer. Sensörleri `ros2 launch kaiaai_bringup monitor_robot.launch.py` ile kontrol edin ve basit
    bir odayla başlayın (ortada tek bir engel).

    **Harita bozuluyor veya robot haritadan kayıyor mu?** Tekerlek hızı muhtemelen komutla
    uyuşmuyor; bunun nedeni genellikle `config.yaml` içindeki yanlış enkoder PPR (pulses per
    revolution, tur başına darbe) değeridir. Değeri `ros2 param get /pet motor.encoder.ppr` ile
    okuyun. Ölçmek için bir tekerlek turundaki enkoder tiklerini sayın ve 4'e bölün (firmware,
    kuadratür kenarları için PPR'yi 4 ile çarpar). Doğru PPR'yi ve ulaşılabilir bir Max RPM
    değerini ayarlayın, sonra sketch verilerini yeniden yükleyin.

    **Düz giderken tarama yana mı kayıyor?** Dönüş doğru görünüyorsa ve odometri kalibre
    edilmişse LiDAR, URDF çerçevesine göre döndürülmüş monte edilmiştir. Sapma (yaw) farkını lazer
    eklemin rpy değerine ekleyin; 180° ters monte edilmiş bir LiDAR için 3.14 rad ekleyin.

## Haritanızı kaydedin ve kapatın

1. **Alt** pencereye tıklayın ve teleoperasyonu durdurmak için **Ctrl+C**'ye basın.

2. Aynı pencerede haritayı kaydedin:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Bu komut `map.pgm` (görüntü) ve `map.yaml` (çözünürlük ve orijin) dosyalarını `C:\maps`
    klasörüne yazar. `Map saved successfully` mesajını bekleyin.

    ![Haritayı kaydedin.](yt:7uo4BGxWHCA@4:23.5)

    ![Harita başarıyla kaydedildi.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Orta ve üst pencerelerde **Ctrl+C**'ye basın ve işlemlerin bitmesini bekleyin.

    ![Tüm görevleri Ctrl+C ile sonlandırın.](yt:7uo4BGxWHCA@4:30)

4. Her terminalde `exit` yazın ve PowerShell'i kapatın.
5. Robotu kapatın.

!!! update "Video çekildiğinden beri"
    `--rm`, konteynerin içinde yapılan değişiklikleri siler (haritanız `C:\maps` içinde
    güvendedir). Düzenlenmiş yapılandırma dosyaları gibi diğer değişiklikleri korumak için çalışan
    konteyneri, ondan çıkmadan *önce* başka bir PowerShell penceresinden commit edin:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    WiFi bilgileriniz gibi gizli bilgiler içeren bir imajı commit etmeyin veya yayımlamayın.

## Haritanızı görüntüleyin

1. Dosya Gezgini'ni açın ve adres çubuğuna `C:\maps` yazın.

    ![Dosya Gezgini'nde C:\maps klasörüne gidin.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm ve map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. `map.pgm` dosyasını PGM açabilen bir görüntüleyicide açın: videodaki gibi Windows için GIMP
   (https://www.gimp.org/downloads/) veya daha hafif olan XnView. Beyaz boş alan, siyah engel,
   gri keşfedilmemiş alandır.

    ![GIMP'te harita.](yt:7uo4BGxWHCA@5:12)

3. Harita döndürülmüş görünüyorsa GIMP'te **View › Flip & Rotate › Rotate 90° counter-clockwise**
   (veya hangisi uygunsa) seçeneğini kullanın.
   Bu, dosyayı değil görünümü döndürür.

    ![GIMP'te görünümü döndürün.](yt:7uo4BGxWHCA@5:18)

!!! tip
    `map.pgm` dosyasını düzenleyip yeniden kaydetmeyin. Robot onu bir sonraki bölümde
    `map.yaml` ile birlikte kullanır.

Temiz bir harita düz duvarlara, kapalı çizgilere ve az sayıda dağınık noktaya sahiptir. Sizinki
çok daha dağınıksa ortamı toparlayın, daha yavaş sürün ve haritayı yeniden çıkarın.

![Temiz bir harita.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Sırada: robot bu haritayı kullanarak kendi başına gitsin.
