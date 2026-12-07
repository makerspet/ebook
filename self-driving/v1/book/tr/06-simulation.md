# 6. Simülasyonda pratik yapın (robot gerekmez)

Video (İngilizce): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

İlgili makale (İngilizce): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Bu bölümü PC yazılımını kurduktan sonra istediğiniz zaman, kitiniz gelmeden bile yapabilirsiniz.
Simüle bir Maker's Pet Mini robotu, 3D robot simülatörü Gazebo'da simüle bir oturma odasında
dolaşır. Simüle bir LiDAR ile "görür" ve gerçek robotla aynı ROS2 haritalama (SLAM) ve navigasyon
(Nav2) yazılımını çalıştırır. Şunları yapacaksınız:

1. Docker konteynerini ve Gazebo simülasyonunu başlatacak,
2. robotu klavyeden sürecek,
3. SLAM'i ve Nav2'yi başlatıp haritanın RViz'de oluşmasını izleyecek,
4. oda keşfedilene kadar robotu haritadaki hedeflere gönderecek,
5. haritayı PC'nize kaydedeceksiniz.

Yazılım kurulduktan sonra yaklaşık 15 dakika sürer. Video Windows'ta kaydedildi; ilgili makaledeki
Ubuntu komutları da burada yer alıyor.

!!! note "Önce neye ihtiyacınız var"
    - **Windows PC:** Bölüm 2'deki gibi kurulmuş WSL2, Docker Desktop, VcXsrv X sunucusu
      (XLaunch), Windows PowerShell ve `kaiaai/kaiaai:iron` Docker imajı.
    - **Ubuntu PC:** Bölüm 8'deki gibi Docker Engine, Terminator ve `kaiaai/kaiaai:iron` imajı.
    - Her iki durumda da Arduino ve firmware adımlarını atlayın.
    - İsteğe bağlı: kaydedilen haritaya bakmak için [XnView](https://www.xnview.com/) (veya
      herhangi bir `.pgm` görüntüleyici).

## Docker'ı, X sunucusunu ve PowerShell'i başlatın (Windows)

1. **Docker Desktop**'ı başlatın ve "Starting the Docker Engine…" işlemi bitene kadar bekleyin.
2. **Images** sekmesinde `iron` etiketli `kaiaai/kaiaai` imajının listelendiğini kontrol edin.
   Listelenmiyorsa Bölüm 2'deki gibi indirin (pull).

![Docker Desktop kaiaai/kaiaai:iron imajıyla çalışıyor.](yt:7RVY4gUWgz4@0:32)

3. **XLaunch**'ı başlatın. **Multiple windows** seçeneğini koruyun, **Display number** değerini
   `0` yapın (varsayılan `-1` değil) ve sihirbazı Bölüm 2'deki gibi tamamlayın. Gazebo ve RViz
   pencereleri bu X sunucusunda görünür.

![XLaunch'ta display number değerini 0 yapın.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. **Windows PowerShell**'i başlatın.

!!! tip
    Aşağıdaki `docker run` komutu `C:\maps` klasörünü konteynerle `/root/maps` olarak paylaşır;
    böylece Docker'da kaydettiğiniz haritalar PC'nize gelir.

## Docker konteynerini başlatın

1. PowerShell'de konteyneri başlatın (yazım hatası yapmamak için komutu ilgili makaleden
   kopyalayın):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   İstem `root@655461ab2cde:/ros_ws#` gibi bir şeye dönüşür. `--name makerspet`, daha sonra aynı
   konteynerde başka terminaller açmanızı sağlar.

![Konteyner çalışıyor; istem root@ ile başlıyor.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. İki terminal daha açın. Ben pencereyi panellere bölüyorum (Windows Terminal'de
   **Alt+Shift+-** tuşlarına basın); sekmeler veya pencereler de olur.
3. Her yeni terminalde çalışan konteynere girin:

    ```
    docker exec -it makerspet bash
    ```

![docker exec ile aynı konteynerde açılmış ikinci bir panel.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Yeni bir panel veya sekme, ROS2 komutlarının çalışmadığı düz PowerShell'de
    (`PS C:\Users\...>`) başlar. Önce `docker exec -it makerspet bash` komutunu çalıştırın ve
    istemin `root@` ile başladığını kontrol edin. Videoda bu hatayı ben de yaptım.

![Hata: bu ros2 komutu PowerShell'e yazılmış. Önce docker exec komutunu çalıştırın.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Ubuntu PC'de

Bunun yerine ilgili makaledeki şu komutları kullanın (Terminator'ı üç terminale bölün):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Haritalar `~/maps` klasörüne kaydedilir.

## Gazebo simülasyonunu başlatın

1. Birinci konteyner terminalinde simüle dünyayı başlatın:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Gazebo penceresini bekleyin; ilk açılış biraz sürer. Terminal
   `Successfully spawned entity [makerspet_mini]` yazdırır.

<div class="pair" markdown="1">
![Gazebo açılıyor.](yt:7RVY4gUWgz4@2:08)
![Simüle oturma odası; robot, alt kısımdaki küçük kırmızı disk.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    ALSA / `Could not open playback device` hatalarını dikkate almayın: Docker'da ses kartı yok.

!!! tip "Gazebo'da gezinmek"
    Fare tekerleği yakınlaştırır, sürüklemek kaydırır. Büyük kırmızı top sadece bir nesnedir;
    robot, üstünde siyah LiDAR olan küçük kırmızı disktir.

## Robotu elle sürün

1. İkinci konteyner terminalinde klavyeyle teleop'u başlatın:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Tuşlarını listeler:

   - `w` / `x`: doğrusal (ileri) hızı artır / azalt
   - `a` / `d`: açısal (dönüş) hızı artır / azalt
   - `s`: düz git (dönmeyi durdur)
   - `Space`: zorla durdur
   - `CAPS`: büyük adımlar
   - `Ctrl-C`: çık

![Gazebo'nun yanında teleop_keyboard; tuş yardımı sağ altta.](yt:7RVY4gUWgz4@2:38)

3. Teleop terminaline tıklayın ve sürün. Her tuş basışı hızı biraz değiştirir. Robot, siz
   değiştirene kadar o hızı korur; durdurmak için **Space**'e basın.

![Robotu sürmek; her tuş basışı yeni bir hız yazdırır.](yt:7RVY4gUWgz4@3:02)

## SLAM'i ve Nav2'yi başlatın

Gazebo ve teleop çalışmaya devam etsin.

1. Üçüncü konteyner terminalinde şunu çalıştırın:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` simülatörün saatini kullanır; `slam:=True` kaydedilmiş bir haritayı
   yüklemek yerine yeni bir harita oluşturur.

![Navigasyon launch komutu.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz açılır. SLAM ile Localization `inactive` gösterir; bu beklenen bir durumdur. Haritada beyaz
   boş zemin, koyu çizgiler duvarlar ve mobilyalar, gri-yeşil keşfedilmemiş alandır.

![Displays ve Navigation 2 panelleriyle RViz.](yt:7RVY4gUWgz4@4:32)

!!! tip "Pencereleri yerleştirmek"
    RViz yan panellerini haritanın sol kenarındaki küçük okla gizliyor, Gazebo'yu sola, RViz'i
    sağa, terminalleri alta yerleştiriyorum. RViz çok darsa **Nav2 Goal** düğmesi araç çubuğunda
    bir `»` işaretinin arkasına gizlenir; pencereyi genişletin.

3. Teleop ile biraz dolaşın ve haritanın büyümesini izleyin.

![SLAM haritayı oluştururken teleop ile sürüş.](yt:7RVY4gUWgz4@5:34)

4. Robotun kendi başına gitmesine izin vermeden önce teleop'u **Ctrl-C** ile durdurun; yoksa
   teleop ve Nav2 hız komutları için birbiriyle çekişir.

![Teleop Ctrl-C ile durduruldu.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Robotu hedeflere gönderin

1. RViz araç çubuğunda **Nav2 Goal**'a tıklayın.

![Nav2 Goal düğmesi.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Robotun gitmesini istediğiniz yere sol tıklayıp basılı tutun.
3. Varışta bakması gereken yöne doğru sürükleyin. Yeşil bir ok hedefi gösterir.
4. Bırakın.

![Tıklayın, basılı tutun ve sürükleyin; yeşil ok hedeftir.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 bir rota planlar (ince pembe çizgi) ve robot onu izler. Varışta navigasyon terminali
   `Reached the goal!` / `Goal succeeded` yazdırır.

![Nav2 bir rota planlar ve robot onu izler.](yt:7RVY4gUWgz4@6:46)

6. LiDAR'ın odanın yeni kısımlarını görmesi için hedef belirlemeye devam edin; tercihen keşfedilmiş
   (beyaz) alanın kenarına.

<div class="pair" markdown="1">
![Keşfedilmemiş bir köşeye uzak bir hedef.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 mobilyaların etrafından dolaşan bir rota planlar.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Robot takılırsa"
    Navigation 2 panelindeki **Recoveries** sayacı artıyorsa yan paneli gösterin, **Cancel**'a
    tıklayın ve daha yakın bir hedef verin.

![Bir hedefi iptal etmek.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Duvarlar, içinde hiç gri-yeşil kalmayan kapalı bir çizgi oluşturana kadar tekrarlayın.

![Bitmiş harita.](yt:7RVY4gUWgz4@9:24)

!!! note
    Odanın tamamının haritasını `teleop_keyboard` ile elle de çıkarabilirsiniz; SLAM her iki
    şekilde de çalışır.

## Haritayı kaydedin

1. Boş bir konteyner terminalinde şunu çalıştırın:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Harita kaydetme komutu.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. `Map saved successfully` mesajını bekleyin. `map.pgm` (harita görüntüsü) ve `map.yaml` (boyut,
   çözünürlük, orijin) `/root/maps` klasörüne gider; bu, Windows'ta `C:\maps`, Ubuntu'da `~/maps`
   klasörüdür.

![Harita kaydedildi: /root/maps/map.pgm ve map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Görüntülemek için `map.pgm` dosyasını XnView'de açın.

![XnView'de kaydedilmiş harita.](frames/living_room_map_viewed_in_xnview.jpg)

## Her şeyi kapatın

1. RViz'i kapatın. `navigation.rviz` dosyasını kaydetmeniz istendiğinde, düzeni değiştirmek
   istemediyseniz **Discard**'a (vazgeç) tıklayın.

![RViz'i kapatırken Discard'a tıklayın.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Navigasyon ve Gazebo terminallerinde **Ctrl-C**'ye basın ve kapanmalarını bekleyin.
3. Her konteyner terminalinde `exit` yazın. `docker run` terminalinden çıkmak konteyneri durdurur
   ve `--rm` onu siler. Haritanız PC'nizde `C:\maps` (veya `~/maps`) içinde güvendedir.

![exit ile konteynerden çıkmak.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
