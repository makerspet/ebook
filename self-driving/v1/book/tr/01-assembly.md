# 1. Robotu monte edin

Video (İngilizce): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Motorları BDC-30P sürücü kartına bağlayacak, şasiyi birleştirecek, ESP32'yi, pili ve LiDAR'ı
takacak ve ESP32'yi bilgisayarınıza bağlayacaksınız. Henüz yazılım gerekmiyor. Adımları bildiğinizde
montaj yaklaşık bir saat sürer; ilk montajınız için daha fazla zaman ayırın.

![Bitmiş robot: ESP32, N20 motorlar ve LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    Video, Şubat 2025 talimatlarını gösterir. "Video çekildiğinden beri" kutuları, ilk çalıştırma ve
    sorun giderme kılavuzundan sonradan gelen düzeltmeleri ekler
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Kitte neler var ve hangi aletler gerekir

Başlamadan önce her şeyi masaya serin:

- **Taban plakası** (yuvarlak, beyaz).
- **Kart direkleri** (4) ve **LiDAR direkleri** (4).
- **Makara tutucuları** (2), **denge makarası** ve **metal mili**.
- **Motor kelepçeleri** (2) ve iki adet **enkoderli N20 redüktörlü motor**.
- **Tekerlekler** (2) ve **lastikler** (2).
- **Motor kabloları** (2): bir ucunda fiş, diğer ucunda açık teller.
- **BDC-30P sürücü kartı** (açık kaynak).
- **Maker's Pet ESP32-E 30 pinli geliştirme kartı modülü**, orijinal 30 pinli ESP32 DOIT DevKit v1 ile uyumlu.
- **LDROBOT LD14P LiDAR** ve **ara kablosu**.
- **LiDAR halkası** (LiDAR'ı tutan beyaz halka).
- 6 adet AA pil için **pil kutusu**.
- İki tür **M3 vida**: *havşa başlı* (düz başlı) vidalar tabanın alt yüzüne takılır; *alyan bombe
  başlı* (yuvarlak başlı) vidalar diğer her yere.

Aletler:

- Havşa başlı vidalar ve vidalı klemensler için bir yıldız tornavida (elektrikli olması isteğe bağlı).
- Alyan bombe başlı vidalar için bir alyan anahtarı veya alyan uç.
- Bir kablo sıyırıcı.
- ESP32 için bir USB kablosu.

![Masaya serilmiş kit.](yt:6GtjAB19GP8@0:16)

!!! tip "Parçaları kendiniz basmak"
    Plastik parçalar açık kaynaktır. Ek D, baskı dosyalarını ve önemli olan tek slicer ayarını
    listeler.

## Motor tellerini karta bağlayın

Kart henüz elinizdeyken önce vidalı klemensleri bağlayın.

1. Karttaki tüm kablo klemenslerinin vidalarını sonuna kadar gevşetin.

![Tüm klemensleri sonuna kadar açın.](frames/open_up_all_terminals.jpg)

2. Bir motor telinin ucundan 8–10 mm izolasyon sıyırın.
3. Açıkta kalan telleri izolasyonun üzerine geri bükün. Kalınlaşan uç daha iyi tutar.
4. Teli, çıplak kısmı **yukarı** bakacak şekilde takın ve vidayı sıkın.

<div class="pair" markdown="1">
![Teli metal kısmı üstte olacak şekilde takın.](yt:6GtjAB19GP8@0:31)
![Klemens vidasını sıkın.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Kalanları da aynı şekilde bağlayın; her motor klemens bloğuna bir motor kablosu. Tutup tutmadığını görmek için her teli hafifçe çekin.

<div class="keep" markdown="1">
İki motor klemens bloğu da aynı sırayı kullanır:

| Klemens | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Tel rengi | kırmızı | beyaz | mavi | yeşil | sarı | siyah |
</div>

!!! note
    Bunlar şu anda gönderilen kabloların renkleridir. Yeni stoktaki kablolar farklı olabilir; öyleyse
    fişteki pin sırasına ve karttaki klemens etiketlerine göre bağlayın.

![İki motor kablosu da bağlandı.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    "Çalışmayan" bir motorun en yaygın nedeni gevşek bir vidalı klemenstir; çoğu zaman sıyrılan uç
    çok kısadır. Emin değilseniz 8–10 mm'den daha uzun sıyırın (bkz.
    [Sorun giderme](#troubleshooting-tips)).

## Şasiyi kurun

### Direkler

1. Dört **kart direğini**, yani kısa direkleri, **havşa başlı M3 vidalarla** taban plakasına takın.
   Her direğin tırnağını gösterildiği gibi yönlendirin: direği ve tırnağını elinizle tutup dikkatlice
   yerine çevirin.

<div class="pair" markdown="1">
![Kart direklerini takın.](frames/attach_board_posts_process.jpg)
![Dört kart direği de yerinde.](frames/attach_board_posts_result.jpg)
</div>

2. Dört uzun **LiDAR direğini** de aynı şekilde, gösterildiği gibi yönlendirerek takın.

<div class="pair" markdown="1">
![LiDAR direklerini takın.](frames/attach_lidar_posts_process.jpg)
![Kart ve LiDAR direkleri yerinde, gösterildiği gibi yönlendirilmiş.](frames/attach_lidar_posts_result.jpg)
</div>

### Denge makarası

1. İki **makara tutucusunu** **alyan bombe başlı M3 vidalarla** tabanın arkasına takın; vidaları biraz gevşek bırakın.

<div class="pair" markdown="1">
![Makara tutucularını takın.](frames/attach_caster_mounts_process.jpg)
![Makara tutucuları yerinde.](frames/attach_caster_mounts_result.jpg)
</div>

2. Metal mili makaranın içinden geçirin.
3. Milin uçlarını iki makara tutucusuna yerleştirin.
4. Makara tutucusu vidalarını sıkın.
5. Makarayı masaya bastırın ve serbestçe dönene kadar tabanı ileri geri yuvarlayın.

<div class="pair" markdown="1">
![Mili makaranın içinden geçirin.](frames/insert_roller_shaft_process.jpg)
![Milin uçlarını makara tutucularına yerleştirin.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Makara yerinde, alttan görünüm.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Makara tutucusu vidalarını sıkın.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Makarayı açmak için tabanı yuvarlayın.](frames/loosen_the_roller_process.jpg)
![Direkler ve makara yerinde, üstten görünüm.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motorlar

1. Her motoru kelepçesine takın; motorun ön yüzü kelepçeyle aynı hizada olsun.
2. Her motoru **üç havşa başlı M3 vidayla** tabana takın; miller dışa baksın.
3. Aşırı sıkmayın; plastik taban eğilebilir.

<div class="pair" markdown="1">
![Motoru motor kelepçesine takın.](yt:6GtjAB19GP8@1:42)
![Motoru tabana vidalayın; aşırı sıkmayın.](yt:6GtjAB19GP8@2:05)
</div>

![İki motor da takılı, miller dışa bakıyor.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Video çekildiğinden beri"
    Hiçbir kart direği tırnağının bir motora değmediğini kontrol edin. Motora bastıran bir direk
    motoru kilitleyebilir; kilitlenen bir motor da enerji verildiğinde yanabilir. Değiyorsa direği
    çevirerek tırnağını uzaklaştırın.

![Kart direği tırnağının motora değmediğinden emin olun.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Video çekildiğinden beri"
    Taban dahil eğilmiş plastik, motor dişlilerine veya enkoder diskine sürtünebilir, motoru
    durdurup yakabilir. Motor vidalarını yalnızca tam oturana kadar sıkın.

### Tekerlekler

1. Her tekerleğin temiz olduğundan, üzerinde döküntü olmadığından emin olun.
2. Her tekerleğin oluğuna bir lastiği çepeçevre bastırarak geçirin.

<div class="pair" markdown="1">
![Lastiği tekerleğe takın.](frames/attach_tire_process.jpg)
![Lastiği parmaklarınızla oluğa bastırın.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Motor milindeki düz yüzeyi ve tekerlek göbeğindeki karşılık gelen düz yüzeyi bulun.

<div class="pair" markdown="1">
![Motor milindeki düz yüzey.](frames/motor_shaft_flat_being_pointed_out.jpg)
![Tekerlek göbeğindeki düz yüzey.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Düz yüzeyleri hizalayın ve tekerleği iki elinizle mile sonuna kadar bastırın.
5. Sürtünmediğini kontrol etmek için her tekerleği elinizle çevirin.

![Tekerleği iki elinizle mile sonuna kadar bastırın. Tekerleğin dönüşünü kontrol edin.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Video çekildiğinden beri"
    Redüktördeki kum veya plastik talaşı dişlileri sıkıştırıp motoru yakabilir. Bu yüzden önce
    tekerlekleri ve göbekleri temizlersiniz.

## Kartı monte edin

1. Her motor kablosunun fişini motorun arkasındaki konnektörle hizalayın ve hafifçe bastırarak takın. Girmiyorsa zorlamayın, hizalamayı kontrol edin.

<div class="pair" markdown="1">
![Fişi motorun soketiyle hizalayın.](frames/align_plug_with_the_motors_receptacle.jpg)
![Fişi hafifçe bastırarak takın.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Kabloları kartın altından geçirin ve telleri motor fişlerinin yanında hafifçe aşağı bükün.

![Kabloları kartın altından geçirin. Telleri motor fişlerinin yanında hafifçe aşağı bükün.](yt:6GtjAB19GP8@2:50)

3. Kartı **dört alyan bombe başlı M3 vidayla** direklere takın.

![Kartı direklere takın.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Her kabloyu takmadan önce motorun konnektörünü kontrol edin: plastik gövdesi pinlerinden yukarı
    kayıp çıkabilir. Bkz. [Sorun giderme](#troubleshooting-tips).

## Pili bağlayın

1. Pil kutusunun tellerini `+BAT`, `GND`, `ExtVmot` vidalı klemensine bağlayın: kırmızıyı `+BAT`'a, siyahı `GND`'ye.
2. Açmadan **önce** kutuplamayı kontrol edin. Ters kutuplama kartı yakar.
3. Bu sefer sıyrılmış iletkenleri geri **bükmeyin**; düz takın.

![Klemensteki pil telleri: kırmızı +BAT'a, siyah GND'ye.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## ESP32 modülünü takın

**Maker's Pet ESP32-E 30 pinli geliştirme kartı modülünü**, USB konnektörü **pil vidalı
klemenslerine** bakacak şekilde kartın soketine takın. Sonuna kadar bastırmadan önce kontrol edin:
ters takılırsa yanlış güç pinlerine bağlanır.

![ESP32 modülünü takın. Yönünü kontrol edin.](frames/check_the_module_orientation.jpg)

!!! note
    Kiti, orijinal 30 pinli ESP32 DOIT DevKit v1 ile uyumlu olan Maker's Pet ESP32-E ile test
    ediyor ve destekliyorum. Başka üreticilerin klonları çalışabilir ama desteklenmez.

## LiDAR'ı hazırlayın

1. **LiDAR halkasını** **üç alyan bombe başlı M3 vidayla** LiDAR'a, arada boşluk kalmayacak şekilde takın.

<div class="pair" markdown="1">
![LiDAR halkasını takın.](frames/attach_lidar_skirt.jpg)
![Halka ile LiDAR arasında boşluk yok.](yt:6GtjAB19GP8@3:40.5)
</div>

## Piller

1. Karttaki açma/kapama anahtarının **OFF** (kapalı) konumda olduğundan emin olun.
2. Kutuya 6 × AA pil takın ve kutuyu gösterildiği gibi tabana yerleştirin.

<div class="pair" markdown="1">
![Açma/kapama anahtarının OFF konumda olduğundan emin olun.](frames/make_sure_power_switch_is_off.jpg)
![Pil kutusunu yerleştirin.](frames/place_the_battery.jpg)
</div>

!!! update "Video çekildiğinden beri: 18650 şarj edilebilir pil tutucu modifikasyonu"
    BDC-30P, **şarj edilemeyen alkalin** piller (6 × AA) için tasarlanmıştır ve yanlış
    kullanıldığında tehlikeli olabilen şarj edilebilir piller için koruması yoktur. **Şarj edilebilir
    pil kullanmanın riski size aittir.**

    Yine de 2 hücreli bir 18650 tutucu kullanırsanız (120 mm tabana sığar):

    - Yalnızca **korumalı** hücreler kullanın (kısa devre, aşırı akım, aşırı şarj ve aşırı deşarj koruması), **seri** bağlı.
    - Hücreleri tutucudan çıkarıp kendi şarj cihazınızda şarj edin.
    - Yaklaşık 3 A sürekli ve 5 A tepe akım için derecelendirilmiş hücreler seçin.
    - Arka direkleri tabanın **dış yedek deliklerine** takın.
    - Pil tutucu dayanağını pilin arkasına, iki yedek deliğe, iki havşa başlı M3 vidayla takın.
    - Yeni arka direk konumlarına uyan **daha geniş LiDAR halkasını** kullanın.

![18650 pil tutucu modifikasyonu.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## LiDAR'ı bağlayın

1. LiDAR ara kablosunun tellerini karttaki `LIDAR` header'ına bağlayın:

    | Header pini | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Tel rengi | siyah | sarı | kırmızı | yeşil |

    Yeni stoktaki kablolarda renkler farklı olabilir; pin etiketlerine göre bağlayın.

![LiDAR tellerini karta bağlayın.](frames/connect_lidar_wires.jpg)

2. Fişi LiDAR'ın konnektörüyle hizalayın ve klik sesi gelene kadar hafifçe itin.
3. Telleri düzgünce katlayın ve LiDAR'ı robotun üzerine yerleştirin.

<div class="pair" markdown="1">
![Fişi hizalayın ve klik sesi gelene kadar hafifçe itin.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Telleri katlayın ve LiDAR'ı yerleştirin.](frames/fold_wires_and_place_lidar.jpg)
</div>

LiDAR'ı firmware yüklenene kadar yerine sabitlemeyin.


## Bilgisayarınıza bağlayın

ESP32-E'nin USB konnektörüne ulaşmak için LiDAR'ı, karta bağlı kalacak şekilde dikkatlice masanın
bir kenarına koyun. ESP32'yi bir USB kablosuyla bilgisayarınıza bağlayın. Robot firmware
yüklemeye hazır.

![Firmware yüklemeye hazır!](yt:6GtjAB19GP8@4:32)

!!! tip
    Bilgisayarınız ESP32'yi görmüyorsa başka bir USB kablosu deneyin. Bazı kablolar yalnızca güç taşır.

## Sorun giderme ipuçları {: #troubleshooting-tips }

**Bir vidalı klemens bağlantısı çalışmıyor.** Genellikle sıyrılan uç çok kısadır. Videodakinden de
uzun sıyırın.

![Telleri gösterilenden de uzun sıyırın.](frames/even_longer_than_shown.jpg)

**Vida plastikte tutmuyor.** Aşırı sıkma yüzünden diş sıyrılmış. Deliğe küçük bir tahta kıymığı
sokun ve vidayı tekrar takın.

![Dişi onarmak için bir tahta kıymığı sokun.](frames/insert_a_splinter_to_fix_thread.jpg)

**Motor konnektörünün gövdesi yukarı kaymış.** Plastik gövde yukarı, konnektör pinlerinin dışına
kayabilir. Kabloyu takmadan önce gövdeyi sonuna kadar geri bastırın.

![Konnektör gövdesi tamamen yukarı kaymış; geri bastırın.](frames/slide_connector_housing_up_fully.jpg)

**Bir motor çalışıyor, diğeri çalışmıyor.** İki motorun bağlantılarını yer değiştirin. Sorun diğer
tarafa geçerse arıza motorda (veya kablosunda); aynı tarafta kalırsa o taraftaki vidalı klemensleri
kontrol edin.

![İki motorun bağlantılarını yer değiştirin.](frames/swap_two_motors_connections.jpg)

**Yeşil enkoder ışıklarını kontrol edin.** Pil bağlı ve açıkken her motorun enkoder kartında yeşil
bir ışık yanmalıdır. Biri sönükse o enkodere güç gelmiyordur: pili, anahtarı, motor-kablo ve
kablo-kart bağlantılarını kontrol edin.

![Motor enkoder ışıklarını kontrol edin.](frames/check_motor_encoder_lights.jpg)

!!! update "Video çekildiğinden beri: kılavuzdan ek motor kontrolleri"
    - Hiçbir **kart direği tırnağı motora değmiyor** (bkz. *Motorlar*).
    - **Açma/kapama anahtarı ON** (açık), pil bağlı ve zayıf değil. ESP32'nin güç LED'i yanmalı.
    - Motor telleri **doğru vidalı klemenslerde**, hiçbiri kopuk veya gevşek değil.
    - **Redüktörde döküntü yok**; dişlileri kilitleyip motoru yakabilir.
    - **Motor vidaları aşırı sıkılmamış**; eğilen plastik dişlilere veya enkoder diskine takılabilir.
    - Motorun iç milini çevirmek için mıknatısı hafifçe döndürün. Serbestçe dönmeli; dönmüyorsa motor veya redüktörü sıkışmış olabilir.
    - Enkoder sensörleri eğilip enkoder tekerleğine değebilir. Dikkatlice geri bükün ve enkoder mıknatısının serbestçe döndüğünü kontrol edin.
    - Hiçbir kablo motorun enkoder mıknatısına sürtünmüyor.

    Firmware ve ROS2'nin çalışmasını gerektiren kontroller, örneğin yalnızca tam hızda ya da tek
    yönde dönen bir motor, ilk çalıştırma bölümündedir.

!!! update "Video çekildiğinden beri: pil bağlı ama güç yok"
    - Karttaki ON/OFF anahtarını kontrol edin.
    - Pil tellerinin doğru klemenslerde ve iyi temas ettiğini kontrol edin; kartın güç klemensindeki gerilimi ölçün.
    - **Kutuplamayı** kontrol edin. Ters kutuplama kartı yakar.
    - Pillerin tutucuda iyi temas ettiğini kontrol edin (sıkı olanları oynatın) ve her birini ölçün.

Sırada yazılımı kurmak ve firmware'i yüklemek var.

![Bitmiş robot. İyi yapımlar!](frames/the_finished_robot.jpg)
