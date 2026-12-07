# 5. Robot kendi başına keşfetsin ve gitsin

Video (İngilizce): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Artık robotunuz kendi başına gidiyor. Önce evinizi keşfeder ve bir harita oluşturur. Ardından
haritayı kaydeder ve RViz'de herhangi bir noktaya tıklarsınız; robot bir rota planlar, oraya gider
ve engellerin etrafından dolaşır.

Robotunuz monte edilmiş, ilk kez çalıştırılmış ve WiFi'a ve PC'nize bağlanmış olmalı. Bölüm 4
işinize yarar: aynı Docker imajını, terminalleri ve RViz'i kullanır. Yaklaşık 30 dakika ayırın;
bunun çoğu robotun keşfini izlemekle geçer.

![Robot bir sandalyenin altından kendi başına geçiyor; RViz haritayı ve planlanan rotayı gösteriyor.](yt:RCPUQmvS37Q@0:14)

## Ortamı hazırlayın

LiDAR engelleri yalnızca sensör yüksekliğindeki tek bir yatay düzlemde görür; daha alçaktaki her
şey görünmezdir. Robot ayrıca kalın halıda ve yüksek eşiklerde takılır.

1. Alçak nesneleri kaldırın veya LiDAR'ın görebilmesi için önlerini kartonla kapatın.
2. Kalın halıları ve yüksek eşikleri kaldırın veya önlerini kapatın.

![Alçak engellerin önünü kartonla kapatın veya onları kaldırın.](yt:81-9q7QfkHs@0:44)

![Kalın halıyı kaldırın.](yt:81-9q7QfkHs@0:46)

!!! update "Video çekildiğinden beri"
    Şunları da hazırlayın:

    - LiDAR'ın algılayamadığı nesnelerin önünü (örneğin kartonla) kapatın: siyah (yansıtmayan),
      şeffaf, lazer düzlemi için fazla alçak, fazla küçük (ince, seyrek örgü gibi), aynalar ve çok
      yansıtıcı nesneler ve parlak yakın kızılötesi ışık altındaki nesneler (güneş ışığı, akkor
      ampuller).
    - Robot kalın halının veya yaklaşık 5 mm'den (1/5″) yüksek eşiklerin üzerinden geçemez.
    - Haritalama sırasında ortamı sabit tutun; örneğin kapıları açıp kapatmayın.
    - Ortamı toparlayın ve engeller arasında bolca boşluk bırakın.
    - Eğimli rampaların önünü kapatın: LiDAR'ın lazer düzlemini eğer ve haritayı bozarlar.

## Robot yazılımını başlatın

Üç komut penceresi kullanacaksınız: biri Docker konteyneri ve robot bağlantısı için, biri
haritalama ve navigasyon için, biri de keşif ve haritayı kaydetmek için.

1. Windows PowerShell'i açın, penceresine tıklayın ve yatay olarak bölmek için **Alt+Shift+-**
   tuşlarına basın. Üst, orta ve alt olmak üzere üç paneliniz olana kadar tekrarlayın.

2. Üst pencerede Docker imajını başlatın:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps`, PC'nizdeki `c:\maps` klasörünü konteynerle paylaşır; böylece
   kaydettiğiniz harita konteyner durduğunda kaybolmaz.

![Üst pencerede Docker imajını başlatın.](yt:81-9q7QfkHs@1:16)

!!! tip
    Önce X sunucusunu başlatın: masaüstünüzden **XLaunch**'ı display number `0` ile çalıştırın
    (Bölüm 2). Bu olmadan RViz penceresini açamaz.

!!! update "Video çekildiğinden beri"
    `kaiaai/kaiaai:iron` imajının yanında bir ROS 2 Jazzy imajı, `kaiaai/kaiaai:jazzy`, de
    mevcut. Kullanmak için komutun sonundaki etiketi değiştirin.

3. Konteynerin yazdırdığı `https://github.com/kaiaai/kaiaai` yardım bağlantısına Ctrl tuşuna
   basılı tutarak tıklayın. Bu bölümdeki her komut oradaki **Command cheat sheets** kısmında,
   kopyalayıp yapıştırmaya hazır olarak bulunur.

![Komut başvurusunu açmak için yardım bağlantısına Ctrl+tıklayın.](yt:81-9q7QfkHs@1:24)

4. Diğer iki pencerenin her birinde konteynerin içinde bir Bash terminali açın:

    ```
    docker exec -it makerspet bash
    ```

![Orta ve alt pencerelerde bir Bash terminali açın.](yt:81-9q7QfkHs@1:30)

## Robotunuza bağlanın

1. Üst pencerede robotunuzla iletişimi başlatın:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Üst pencerede robot iletişimini başlatın.](yt:81-9q7QfkHs@1:48)

2. Robotunuzu açın ve yere koyun. WiFi'a ve PC'nize bağlandığında üst pencere robotun mesajlarını
   yazdırır.

![Robot bağlandı: üst pencere mesajlarını gösteriyor.](yt:81-9q7QfkHs@2:02)

## Robot keşfetsin ve harita oluştursun

1. Orta pencerede haritalamayı, navigasyonu ve görselleştirmeyi başlatın. `slam:=True`, navigasyon
   sırasında yeni bir harita oluşturur (SLAM: simultaneous localization and mapping, eşzamanlı
   konum belirleme ve haritalama):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Orta pencerede haritalamayı ve navigasyonu başlatın.](yt:81-9q7QfkHs@2:14)

2. RViz, haritanın başlangıcı ve solda **Navigation 2** paneliyle açılır.

![Haritanın başlangıcı ve Navigation 2 paneliyle RViz.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Alt pencerede keşfi başlatın:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Alt pencerede keşfi başlatın.](yt:81-9q7QfkHs@2:34)

4. Robotunuzun keşfini izleyin. Yazılım, keşfedilecek bir şey kalmayana kadar onu sürekli
   *sınırlara* (frontier), yani haritalanmış ve bilinmeyen alanlar arasındaki kenarlara gönderir.

![Robot keşfettikçe harita büyür.](yt:81-9q7QfkHs@2:52)

5. Hiç sınır kalmadığında robot başlangıç noktasına döner ve alt pencere
   `All frontiers traversed/tried out, stopping.` mesajını yazdırır.

![Keşif bitti: harita tamamlandı.](yt:81-9q7QfkHs@2:56)

## Haritayı kaydedin

1. Keşfi durdurmak için alt pencerede Ctrl-C'ye basın.

2. Aynı pencerede haritayı kaydedin:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. `Map saved successfully` mesajını arayın. Harita iki dosyadan oluşur: `/root/maps/map.pgm`
   (görüntü) ve `/root/maps/map.yaml` (ayarları); ikisi de PC'nizde `c:\maps` içinde de bulunur.

![Harita kaydedici başarılı olduğunu bildiriyor.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Robotu bir hedefe gönderin

Navigasyon yeni haritanızla hâlâ çalışıyor; bu yüzden robotu hemen bir yerlere gönderebilirsiniz.

1. RViz araç çubuğunda **Nav2 Goal**'a tıklayın.

![Nav2 Goal'a tıklayın.](yt:81-9q7QfkHs@3:24)

2. Haritada robotun gitmesini istediğiniz yere tıklayıp basılı tutun.
3. Varışta bakması gereken yönü belirlemek için sürükleyin (yeşil ok).
4. Bırakın ve robotunuzun kendi başına gidişini izleyin.

<div class="pair" markdown="1">
![Hedefe tıklayıp basılı tutun.](yt:81-9q7QfkHs@3:26)
![Yönü belirlemek için sürükleyin, sonra bırakın.](yt:81-9q7QfkHs@3:28)
</div>

![Robot planlanan rotayı (ince çizgi) izleyerek hedefe gider.](yt:81-9q7QfkHs@3:30)

5. Birkaç hedef daha deneyin.

## Kaydedilmiş haritayla kendi başına gidin

Bir dahaki sefere keşfi atlayın ve kaydedilmiş haritayı yükleyin.

1. Haritalamayı ve navigasyonu durdurmak için orta pencerede Ctrl-C'ye basın.

2. Orta pencerede navigasyonu kaydedilmiş haritanızla başlatın:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Navigasyonu kaydedilmiş haritayla başlatın.](yt:81-9q7QfkHs@4:06)

3. RViz kaydedilmiş haritayı gösterir. Robot henüz nerede olduğunu bilmez; bu yüzden
   **Navigation 2** paneli `unknown` gösterir.

4. Araç çubuğunda **2D Pose Estimate**'e (konum tahmini) tıklayın.

![2D Pose Estimate'e tıklayın.](yt:81-9q7QfkHs@4:20)

5. Haritada robotun *şu anki* konumuna tıklayıp basılı tutun, baktığı yöne doğru sürükleyin ve
   bırakın.

![Robotun konumuna tıklayın ve yönüyle eşleşecek şekilde sürükleyin.](yt:81-9q7QfkHs@4:28)

6. Yeşil oklardan oluşan bir bulut belirir: robotun konumuyla ilgili tahminleri. Robot ilerleyip
   LiDAR okumalarını haritayla eşleştirdikçe bulut daralır. Robot hazır.

![Yeşil parçacık bulutu tahmini konumu gösterir.](yt:81-9q7QfkHs@4:32)

7. Daha önce olduğu gibi **Nav2 Goal** ile bir hedef belirleyin.

8. **Navigation 2** paneli, navigasyonun ve konum belirlemenin `active` olup olmadığını, tahmini
   varış süresini, kalan mesafeyi, geçen süreyi ve kurtarma (recovery) sayısını gösterir.

![Navigation 2 paneli navigasyon durumunu gösterir.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Kapatın

1. Her pencerede Ctrl-C'ye basın.

2. Docker konteynerini durdurmak için üst pencerede `exit` yazın. Konteyner `--rm` ile
   başlatıldığı için silinir; haritanız `c:\maps` içinde güvendedir.

3. PowerShell'i kapatın.

## Navigasyon başarısız olursa: "Goal Failed" hataları

**Goal Failed**, robotun hedefinize giden güvenli bir rota bulamadığı anlamına gelir. Genellikle
engeller birbirine çok yakındır. Robot çevresinde bolca boşluk ister: rota bir engele çok yakın
geçiyorsa, ona değmese bile robot gitmeyi reddeder.

Düzeltmek için:

- Temiz bir harita çıkarın. Harita eğri veya dağınıksa yavaş sürerek yeniden çıkarın.
- Engelleri kaldırın.
- Kalanların arasında bolca boşluk bırakın.

![Güzel, temiz bir harita.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    PC'niz çok yavaşsa navigasyon da başarısız olur.
    `Transform data too old when converting from odom to map` gibi hatalara dikkat edin: odometriyi
    işlemek çok uzun sürmüştür. Diğer ağır programları kapatın veya daha hızlı bir PC kullanın.

## Navigasyonu ayarlama

Haritalamayı ve navigasyonu ayarlamak için `navigation.yaml` dosyasını düzenleyin. Konteynerin
içinde şuradadır:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Ayar yapmak deneme gerektirir; eğitimler için "ROS2 Nav2 tuning" diye arayın. En büyük olasılıkla
değiştireceğiniz ayarlar:

- **Hız.** Otonom hızı teleop değil, Nav2 controller belirler. `controller_server` içinde,
  `FollowPath` altında:
  - `max_vel_x`: m/s cinsinden en yüksek ileri hız (varsayılan 0.22). Kademeli olarak, örneğin
    0.30'a yükseltin ve `max_speed_xy` değerini de aynı yapın.
  - `max_vel_theta`: rad/s cinsinden en yüksek dönüş hızı (varsayılan 1.0).
  - `acc_lim_x` ve `acc_lim_theta`: isteğe bağlı olarak hedef hıza daha çabuk ulaşmak için.
- **Inflation radius (şişirme yarıçapı).** Robotun engellerden ne kadar uzak durduğu. Büyük değer
  daha güvenlidir ama dar alanlarda daha fazla "Goal Failed" hatasına yol açar.

!!! warning
    `max_vel_x` değerini, aktarma organlarının mekanik sınırı olan 0.4 m/s'nin rahatça altında
    tutun (200 RPM motor, %90'a düşürülmüş). Yüksek hız planlayıcıya tepki için daha az zaman da
    bırakır; bu yüzden değerleri küçük adımlarla yükseltin ve her değişikliği test edin.

Değişiklikleri uygulamak için navigasyon launch'ını yeniden başlatın (Ctrl-C, sonra yeniden
başlatın). `--rm` konteyneri durduğunda düzenlemelerinizi kaybeder; korumak için çıkmadan önce
bir Windows komut penceresinden konteyneri imajınıza commit edin:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    `navigation.yaml` varsayılanlarından daha iyi değerler mi buldunuz? Lütfen bunları Maker's Pet
    destek forumunda paylaşın.

!!! note "Birden fazla robot çalıştırmak"
    Her robot için, her biri benzersiz bir `--name` ve ana makine UDP portuna sahip ayrı bir
    Docker konteyneri başlatın ve her robotun WiFi yapılandırmasını kendi portuna yönlendirin.
    Örneğin (diğer seçenekler yukarıdaki gibi):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Ardından `docker exec -it makerspet1 bash` veya `docker exec -it makerspet2 bash` ile bir
    terminal açın.
