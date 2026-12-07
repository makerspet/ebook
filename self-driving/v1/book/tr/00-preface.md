# Bu kitap hakkında

Bu adım adım kılavuz, sizi bir torba parçadan, evinizin haritasını çıkaran ve haritada
tıkladığınız herhangi bir noktaya kendi başına giden kendi LiDAR'lı robotunuza götürür. Robotu
monte edecek, evinizin haritasını çıkaracak, programlayacak ve bir yapay zekâ asistanına
sürdüreceksiniz. Kitap, Maker's Pet video kursumu takip eder; videolar kaydedildikten sonra
robotu yapanlardan topladığım düzeltmeleri ve ipuçlarını ekler ve hepsini çalışma masanızda
okuyabileceğiniz tek bir yerde toplar.


## Ne yapacaksınız

Robotun çapı yaklaşık 120 mm. Arduino IDE ile programlanan bir ESP32 mikrodenetleyici, enkoderli
iki N20 redüktörlü motoru sürer ve dönen bir LiDAR mesafe sensörünü okur. ESP32, WiFi üzerinden
PC'nizde çalışan ROS 2 (Robot Operating System, robot işletim sistemi) ile konuşur. Ağır işi ROS 2
yapar: haritaları oluşturur, robotun nerede olduğunu hesaplar ve engellerin etrafından dolaşan bir
rota planlar.

Robotunuz tamamlandığında şunları yapabilir:

- **Evinizin haritasını tamamen kendi başına çıkarmak**, SLAM ve sınır (frontier) keşfiyle
- **Haritada seçtiğiniz herhangi bir yere kendi başına gitmek**, yol boyunca engellerden kaçınarak
- **PC klavyenizden elle sürülmek**
- **LiDAR okumalarını** ekranınızda canlı **göstermek**
- **3D simülasyonda çalışmak**, sanal bir dünyanın haritasını çıkarıp orada gezinerek
- Davranışını değiştirmek veya sensör verilerini işlemek için Python ya da C++ ile **yeniden programlanmak**

![Bitmiş robot, oluşturduğu canlı haritanın yanında kendi başına gidiyor.](frames/finished_robot_navigating_on_its_own.jpg)

## Neye ihtiyacınız var

- **Robot parçaları.** Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack* montaj kiti
  (BLD-120MM-PACK), BDC-30P sürücü kartı, bir Maker's Pet ESP32-E geliştirme kartı ve bir LDROBOT
  LD14P LiDAR dahil her şeyi içerir. 3D yazıcınız varsa plastik parçaları kendiniz basabilirsiniz;
  baskı dosyaları Ek D'de listelenmiştir.
- **Altı adet AA alkalin pil.**
- Windows 10/11 veya Ubuntu 22.04 çalıştıran **bir PC.** Robotun "beynini" PC çalıştırır; bu
  yüzden daha hızlı bir PC daha akıcı haritalama ve navigasyon sağlar.
- Hem robotun hem de PC'nin bağlanabildiği **2.4 GHz bir WiFi ağı.** ESP32, 5 GHz kullanamaz.
- ESP32 için **bir USB veri kablosu.** Bazı kablolar yalnızca güç taşır ve çalışmaz.
- **Küçük bir tornavida ve bir kablo sıyırıcı.**

Robotik deneyimi gerekmez.

**Donanım isteğe bağlı.** Fiziksel bir robot olmadan da öğrenebilirsiniz. Bölüm 6, PC'nizde 3D
bir dünyada simüle bir robot çalıştırır; onu orada sürer, bir odanın haritasını çıkarır ve
hedeflere gönderirsiniz. Bölüm 7'deki programlar simüle robotta da çalışır. Tek ihtiyacınız PC.

**Ne kadar sürer.** Daha önce buna benzer bir kit yaptıysanız yazılım kurulumu, montaj ve ilk
çalıştırma için her birine yaklaşık bir saat ayırın. İlk kez yapıyorsanız bir gün ayırın.

## Bu kitap nasıl düzenlendi

| Bölüm | Ne yapacaksınız | Video |
|---|---|---|
| 1. Robotu monte edin | Mekanik ve elektrik parçalarını birleştirin | 5 dk |
| 2. Windows PC'ye yazılımı kurun | Arduino IDE'yi, firmware'i, WSL2'yi, Docker'ı ve bir X sunucusunu kurun | 7 dk |
| 3. Firmware'i yükleyin ve robotu ilk kez çalıştırın | ESP32'yi programlayın, WiFi'a bağlayın, motorları ve LiDAR'ı test edin | 9 dk |
| 4. Robotu sürerek evinizin haritasını çıkarın | İlk haritanızı oluşturmak için robotu klavyeyle sürün | 6 dk |
| 5. Robot kendi başına keşfetsin ve gitsin | Otonom keşif ve hedeflere navigasyon | 6 dk |
| 6. Simülasyonda pratik yapın | Aynı haritalama ve navigasyon, 3D simülatörde, donanım gerekmeden | 10 dk |
| 7. Robotunuzu programlayın | İki Python programı (en yakın nesneye dön, beni takip et), ardından sürüşü bir yapay zekâ asistanına bırakın | |
| 8. Windows yerine Ubuntu PC kullanın | Bölüm 2 ve 3, Linux yoluyla | 13 dk |
| Ek A | Ubuntu'yu Windows'ta sanal makinede çalıştırmak | 6 dk |
| Ek B | Sorun giderme ve SSS | |
| Ek C | Hızlı başvuru: komutlar, LED kodları ve bağlantılar | |
| Ek D | Robotun plastik parçalarını 3D yazıcıda basmak | |

<div class="keep" markdown="1">
Yolunuzu seçin:

- **Windows PC:** Bölüm 1 → 2 → 3 → 4 → 5.
- **Ubuntu PC:** Bölüm 1 → 8 → 4 → 5.
- **Henüz robotunuz yok mu?** PC yazılımını kurun (Bölüm 2 veya 8, Arduino kısımlarını atlayarak),
  sonra doğrudan Bölüm 6 ve 7'ye geçin.
</div>

Her bölüm, videosunun bağlantısıyla başlar. Görseller o videodan alınmış karelerdir; bir adım
resimden anlaşılmıyorsa videonun o kısmını izleyebilirsiniz.

<div class="page-break"></div>

## Gösterim kuralları

Yazacağınız komutlar şöyle gösterilir:

```
docker container stop makerspet
```

`docker` ile başlayan komutlar bir Windows PowerShell (veya Ubuntu terminal) penceresinde
çalışır; `ros2` ile başlayan komutlar ise robot yazılımının Linux terminalinde çalışır. Bu
terminali nasıl açacağınızı Bölüm 3 gösterir.

!!! update "Video çekildiğinden beri"
    Bunun gibi kutular, videolar yayımlandıktan sonra yapılan düzeltmeleri ve eklemeleri gösterir.
    Kitap ile bir video çeliştiğinde kitaba uyun.

!!! tip
    İpuçları bir adımı kolaylaştırır veya sizi sık yapılan bir hatadan korur.

!!! warning
    Uyarılar robotunuzu, pillerinizi veya PC'nizi korur. Lütfen atlamayın.

## Yazılım sürümleri

Bu baskı; Kaia.ai firmware 0.8.0 (ROS 2 Iron), ESP32 Arduino kart paketi 2.0.17 ve
`kaiaai/kaiaai:iron` Docker imajı için yazıldı. Bir ROS 2 Jazzy imajı, `kaiaai/kaiaai:jazzy`, de
mevcut; Bölüm 8'e bakın.

<div class="page-break"></div>

## Açık kaynak ve nereden yardım alınır

Bu projedeki her şey açık kaynaktır. Robot yazılımı Apache 2.0 lisanslıdır; dilediğiniz gibi
fork'layıp değiştirebilirsiniz, lütfen kaynak belirtin.

Takılırsanız önce Ek B'ye bakın. Sorununuz orada yoksa
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
adresindeki destek forumunda veya [Maker's Pet Discord sunucusunda](https://discord.gg/3y2JKz5T25)
sorun. Güncel montaj notları her zaman
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) adresindedir.

İyi yapımlar!
