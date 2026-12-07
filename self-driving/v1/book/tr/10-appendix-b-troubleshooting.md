# Ek B. Sorun giderme ve SSS

En sık karşılaşılan sorunlar, belirtilerine göre. En güncel sürüm
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) adresindedir.

İpuçlarını iki yerde arayın:

- **ESP32.** USB ile bağlayın, Arduino Serial Monitor'ü (seri monitör) 115200 baud'da açın ve EN
  (reset) düğmesine basın. Firmware yapılandırmasını, bağlantı ilerlemesini ve telemetriyi yazdırır
  (bkz. B.9).
- **ROS2.** ROS2'yi başlattığınız terminaldeki çıktıyı okuyun.

## B.1 Nereden yardım alınır

Sorununuz bu ekte yoksa şuralarda sorun:

- Destek forumunda: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- [Maker's Pet Discord sunucusunda](https://discord.gg/3y2JKz5T25).

Serial Monitor çıktınızı, ROS2 çıktısının tamamını, tam `docker run` komutunuzu, sisteminizi (WSL'li
Windows, Ubuntu, sanal makine) ve kablolama fotoğraflarını ekleyin. Navigasyon sorunlarında RViz'in
ve terminalin ekran kaydını, ayrıca robotun telefonla çekilmiş bir videosunu da ekleyin.

## B.2 Güç ve piller

### Pil bağlı ama güç yok

- Karttaki ON/OFF anahtarını kontrol edin.
- Pil kablolarının doğru vidalı klemenslerde olduğunu ve iyi temas ettiğini kontrol edin. Kartın güç
  klemenslerindeki gerilimi ölçün.
- Kutupları kontrol edin. **Ters kutuplama kartı yakar.**
- Pilleri yuvalarında oynatın. Her pili ve pil kutusu uçlarındaki gerilimi ölçün.
- Anahtar ON konumundayken ESP32 güç LED'inin yandığını kontrol edin.

### 6×AA yerine 18650 Li-Ion pil kullanabilir miyim?

BDC-30P kartı alkalin piller için tasarlanmıştır ve şarj edilebilir piller için **kart üzerinde
koruması yoktur**. Yine de kullanacaksanız 120 mm taban, 2'li bir 18650 pil tutucusunu alır:

- Seri bağlı **korumalı** piller kullanın (kısa devre, aşırı akım, aşırı şarj, aşırı deşarj vb.).
- Şarj etmek için pilleri çıkarıp kendi şarj cihazınızda şarj edin.
- Robot sürekli olarak yaklaşık 3 A'e, tepe değerde yaklaşık 5 A'e kadar akım çeker; tipik tüketim
  çok daha düşüktür (bkz. [Güç tüketimi](#power-consumption)).

Arka direkleri tabanın dış taraftaki yedek deliklerine takın, pil tutucu dayanağını iki M3 havşa
başlı vidayla pilin arkasına sabitleyin ve arka direklerin konumuna uyan daha geniş LiDAR halkasını
kullanın.

!!! warning
    Şarj edilebilir pil kullanmak sizin sorumluluğunuzdadır.

!!! tip
    18650 tutucusu LiDAR direklerine çarpıyorsa montajı Bölüm 1'deki 18650 modu fotoğrafıyla
    karşılaştırın: arka direkler tabanın dış taraftaki yedek deliklerine takılır.

### Motorları hangi pil gerilimi sürer? (Vbat, Vmot, JP2)

Kart, pil gerilimini (Vbat) yaklaşık 2 V pay bırakarak motor gerilimine (Vmot) **yükseltir**:

- 12 V Vmot için (JP2 kapalı, varsayılan) Vbat yaklaşık 6–10 V olmalıdır. 3S LiPo (11.1 V)
  güvenilir çalışmaz; 2S bir paket (yaklaşık 7.4 V) kullanın.
- 24 V Vmot için (JP2 açık) Vbat yaklaşık 6–21 V olabilir.

JP2, Vmot çıkışını seçer; ham pil gerilimini motorlara geçirmez.

### Güç tüketimi {: #power-consumption }

9 V pille, ESP32 ROS2 PC'sine WiFi üzerinden bağlıyken (USB çıkarılmış), LDROBOT LD14P LiDAR
çalışırken ve iki 12 V N20 motorla, firmware 0.8.0-iron ile ölçülmüştür:

| Durum | Pil akımı |
|---|---|
| İki motor da kapalı | yaklaşık 240 mA |
| İki motor da tam güçte, serbestçe dönüyor | yaklaşık 430–450 mA |

## B.3 Motorlar ve enkoderler

### Bir motor dönmüyor veya garip davranıyor

Mekanik ve kablolamayla başlayın:

- Kartın direk tırnağının bir motora değmediğinden emin olun (şekle bakın). Sıkışan bir motor
  yanabilir.
- Anahtarın ON konumunda, pillerin bağlı ve yeni olduğunu kontrol edin.
- **Motor bağlantılarını iki kez kontrol edin**, en sık karşılaşılan sorun budur:
    - Motorun konnektör yuvası yukarı kayıp pinlerinden çıkabilir. Sonuna kadar geri bastırın.
    - Motor kablolarının doğru vidalı klemenslere gittiğinden emin olun.
    - Vidalı klemensteki bir kablo kopabilir ya da temas etmeyebilir. Güvenilir bağlantılar için
      Bölüm 1'i izleyin.
- Her motordaki yeşil LED'i kontrol edin. Sönükse enkoderin gücü yoktur: pili, anahtarı ve iki
  uçtaki kablo bağlantılarını kontrol edin.
- Redüktöre kir girmesin; dişlileri kilitleyip motoru yakabilir.
- Motor vidalarını aşırı sıkmayın. Eğilen plastik (taban dahil) dişlilere veya enkoder diskine
  sürtüp motoru yakabilir.
- Motorun iç milini döndürmek için mıknatısı nazikçe çevirin. Serbestçe dönmelidir; dönmüyorsa
  motor veya redüktörü sıkışmış olabilir.
- Eğilen enkoder sensörleri enkoder tekerine değebilir. Geri bükün ve mıknatısın serbestçe
  döndüğünü kontrol edin.

![Direk tırnağı motora değmemelidir; burada değiyor.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Sonra test edin: ROS2'de teleop'u başlatın ve motorları ileri döndürmek için **W**'ye basın.

### Bir motor hiç hareket etmiyor

- Enkoder mıknatısını engelleyen kablo olup olmadığını kontrol edin.
- İki motorun da mekanik olarak sıkışmadığını kontrol edin.
- M1 ve M2 kablolarının karta sıkıca bağlı olduğunu kontrol edin.
- Pillerin yeni olduğunu kontrol edin.

### Bir motor çalışıyor, diğeri çalışmıyor

İki motorun yerini değiştirin (bkz. Bölüm 1). Sorun motorla birlikte yer değiştirirse arıza motorda
veya kablosundadır; aynı tarafta kalırsa o taraftaki kart bağlantılarını kontrol edin.

### Bir motor, ne komut verirseniz verin tek yönde tam hızda dönüyor

İleri, geri ve dur komutlarının hepsi aynı sonucu verir.

- Motorun ENCA ve ENCB enkoder kablolarının yerini değiştirin.
- İki enkoder kablosunun da güvenilir şekilde bağlı olduğunu kontrol edin.

### Bir motor yalnızca tam hızda dönüyor ama yön değiştiriyor

Büyük olasılıkla bir enkoder kablosunun kartta veya motorda bağlantısı kötüdür.

### İki motor da sabit bir hızda dönüyor ve tuşa tekrar tekrar basmak bunu değiştirmiyor

Genellikle motor kablolamasıdır. M+ ile M−'nin ve/veya ENCA ile ENCB'nin yerini değiştirmeyi deneyin
([forum #63](https://github.com/makerspet/support/discussions/63)).

### Bir motor ters yönde dönüyor ama bunun dışında doğru tepki veriyor

Motorun ENCA ve ENCB kablolarının yerini değiştirin, ardından M1 ve M2 kablolarının yerini değiştirin.

### Bir motor düzensiz dönüyor

- Gevşek kablo bağlantılarını kontrol edin.
- Üçüncü taraf motorlarla (Maker's Pet'ten olmayan) `config.yaml` içindeki motor PID katsayılarını
  ayarlamanız gerekebilir.

### Motorun hızı aniden değişiyor

Motorun enkoder kartındaki lehimleri kontrol edin ve gevşek bileşenleri yeniden lehimleyin.

![N20 enkoder kartında kötü lehimlenmiş bir Hall sensörü.](yt:jNF1pKFe9b8@0:02)

### Bir motor açılışta, WiFi bağlanmadan önce tam hızda dönüyor

Bazı ESP32 motor sürücü GPIO'ları açılış veya reset sırasında boşta kalır ya da HIGH olur ve
firmware kontrolü alana kadar motoru tam hızda döndürür. Bu bir kablolama hatası değildir. Bu
pinleri `setup()`'ın en başında `digitalWrite(pin, LOW);` ile LOW yapın.

### Motorum dönmüyor, hız değiştirmiyor veya durmuyor (harici motor sürücü)

Ayrı bir motor sürücü kartıyla firmware, sürücünün IN1/IN2 girişlerine PWM uygular. TB6612FNG,
DRV8871, DRV8833, DRV8835 ve L298N'nin hepsi çalışır. İki şey gerekir:

1. **Sürücünün enable pinlerini HIGH tutun**, yoksa motor hareket etmez. TB6612FNG'de PWMA, PWMB ve
   STBY'yi HIGH'a bağlayın; L298N'de ENA ve ENB'yi (kart üzerindeki jumper'larla veya 5 V'a).
   Bunları ya kabloyla HIGH'a bağlayın ya da `setup()`'ın başına `digitalWrite(PWMA, HIGH);` (vb.)
   ekleyin.
2. **`config.yaml` içinde sürücü tipini ayarlayın** (bu sürücüler için `IN1_IN2`) ve her motorun
   GPIO'larını eşleyin. Bir tekerlek ters dönüyor veya durmuyorsa o motorun `in1`/`in2`'sinin ya da
   enkoder `a`/`b`'sinin yerini değiştirin.

[TB6612FNG örneğine](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
aşağıdaki şemaya ([forum #24](https://github.com/makerspet/support/discussions/24)) ve
[yapılandırma dosyası başvurusuna](https://blog.kaia.ai/kaiaai-configuration-file) bakın. ESP32'nin
sınırlamaları dahilinde istediğiniz GPIO'ları seçin
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
Bu şekilde bağlanan bir L298N, değiştirilmemiş firmware ve `config.yaml` ile çalışır
([forum #77](https://github.com/makerspet/support/discussions/77)).

![30 pinli bir ESP32'ye TB6612FNG kablolaması; GPIO numaraları örnektir. Forum #24'ten.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Dahili kontrolcülü bir BLDC motor kullanmak (ESC tipi, FG çıkışlı)

Beş kablolu "ESC tipi" BLDC motorların dahili sürücüsü vardır, bu yüzden harici ESC gerekmez.
`config.yaml` içinde `motor.driver.type: PWM_CW` ve `motor.encoder.type: FG` ayarlayın, ardından her
tarafın FG, PWM ve CW GPIO'larını eşleyin.

- FG yalnızca hızı bildirir, yönü değil; yön CW/CCW girişini izler.
- PID yaklaşık 1000 PPR'ye ihtiyaç duyar. Düşük PPR'li bir FG sinyali düşük hızda kontrolü
  titrek yapar.

!!! warning
    BLDC motorun PWM ve CW girişleri dahili olarak 12 V veya 24 V'a pull-up yapılmış olabilir; bu
    ESP32'ye zarar verir. Bir lojik seviye dönüştürücü kullanın.

### Tekerlek enkoderleri yerine IMU (BNO055, MPU6050) kullanabilir miyim?

Hayır. Dahili IMU desteği yok ve motor PID'si RPM'i kontrol etmek için enkoderlere ihtiyaç duyar.
Odometri olmadan haritalama ve navigasyon yapabilirsiniz (`navigation.yaml` içinde bir seçenek), ama
enkoderler olmadan yapamazsınız. IMU verisi akıtmak mümkün ama kolay değil: WiFi/UDP bağlantısı
yüksek hızlı IMU paketlerinin bir kısmını düşürür.

## B.4 Arduino IDE: derleme ve yükleme

### Derleme "This code runs on ESP32" hatasıyla başarısız oluyor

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

Kartınızı **Tools → Board → ESP32 Arduino** altında seçin (genellikle ESP32 Dev Module). ESP32
Arduino listede yoksa Espressif ESP32 kart paketini ekleyin (Bölüm 2 ve 8).

### Hangi ESP32 kart paketi sürümünü kullanmalıyım?

**2.0.17**'yi kullanın.

- 2.0.15 değil: HardwareSerial'ı bozuk olduğu için LiDAR veri döndürmez. 2.0.16 veya daha yenisini
  kullanın.
- 3.x değil: `ledcAttachPin` ve `ledcSetup` kaldırıldığı için firmware derlenmez.

### "use of deleted function MotorController()" veya "ledcAttachPin was not declared"

Arduino IDE 2.x Library Manager, firmware'in MotorController ve PID kütüphanelerini sessizce aynı
adlı başka kütüphanelerle değiştirebilir. Firmware'in kütüphanelerini Arduino kütüphane klasörünüze
geri kopyalayın ve adlarını değiştirin (örneğin `MotorController_kaia`).

Sketch'in `#include` satırlarını değiştirmeniz gerekmez: Arduino kütüphaneleri klasör adlarından
değil, başlık dosyalarından bulur. Alternatif olarak Arduino IDE'yi sıfırdan yeniden kurun ve hiçbir
üçüncü taraf kütüphane kurmayın; yalnızca firmware ile gelenleri kullanın.

### Yükleme "Failed to connect to ESP32: No serial data received" hatasıyla başarısız oluyor

Yükleme `Connecting......` satırında durur:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Yeniden deneyin ve `Connecting...` görünür görünmez ESP32'nin **BOOT** düğmesini 3–5 saniye basılı
tutup bırakın. Aynısı sketch verileri (SPIFFS) yüklemeleri için de geçerlidir. Bazı kartlarda BOOT
hiç gerekmez.

### Ubuntu'da yükleme başarısız oluyor: "No module named 'serial'"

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

pyserial'ı kurun (Bölüm 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE, ESP32'nin COM portunu algılamıyor

- ESP32'nin beslendiğinden ve güç LED'inin yandığından emin olun.
- Başka bir USB kablosu deneyin. Bazıları veri hattı olmayan **yalnızca şarj** kablolarıdır.
- ESP32'nin USB-seri çipi arızalanabilir. ESP32'yi başka bir PC'de, başka bir ESP32'yi de kendi
  PC'nizde deneyin.

### SPIFFS yüklemesi başarısız oluyor: "No port specified" veya "Could not open COM3"

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Arduino IDE'yi yeniden başlatın ve tekrar deneyin.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Serial Monitor'ü kapatın**; en sık neden budur, portu o tutar.
- ESP32'nin bağlı olduğundan ve USB seri portunun çalıştığından emin olun.
- Başka bir PC veya başka bir ESP32 deneyin.

### SPIFFS yüklemesi başarısız oluyor: "SPIFFS_write error(-10010)"

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Sketch'in `data` klasöründeki bir dosya adı çok uzun. Adları en fazla 30 karakter tutun.

### SPIFFS yüklemesi başarısız oluyor: "This chip is ESP32-S3 not ESP32"

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Arduino IDE'de doğru kartı seçin.

### SPIFFS yükleme komutu Arduino IDE 2.x'te görünmüyor

Arduino IDE 2.x ayrı bir SPIFFS yükleme eklentisi gerektirir (Bölüm 2): eklentinin `.arduinoIDE`
klasörünün içindeki her şeyi `C:\Users\<your user name>\.arduinoIDE\plugins\` klasörüne kopyalayın ve
IDE'yi yeniden başlatın. Komut hâlâ görünmüyorsa 2.x'in yanına SPIFFS eklentisiyle birlikte Arduino
IDE 1.8.19'u kurun ([forum #87](https://github.com/makerspet/support/discussions/87)).

### Ubuntu'da SPIFFS yüklemesi nedensiz başarısız oluyor

Eklenti imajı oluşturur, yüklemeyi denemiyor gibi görünür ve başarısız olur:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Bunun yerine sketch verilerini bir Windows PC'den yükleyin. Bir kullanıcı Ubuntu 24.04'te Arduino IDE
1.8.19 ile bunu her seferinde yaşadı; Windows'ta Arduino IDE 2.x çalıştı
([forum #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor anlamsız karakterler yazdırıyor

- Serial Monitor'ü 115200 baud'a ayarlayın.
- ESP32'nin EN (reset) düğmesine basın. Anlamsız karakterler genellikle firmware yüklemesinin hemen
  ardından görünür.

### Hangi ESP32 kartları destekleniyor?

ESP32, ESP32-S3 ve ESP32-E. Her birinin firmware'in
[data klasöründe](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) eşleşen bir
yapılandırma dosyası var. Kitteki kart varsayılan
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
dosyasını kullanır.

!!! warning
    Düz bir ESP32'de ESP32-S3 yapılandırması (ya da tersi), kartın sürekli WiFi kurulum (AP)
    moduyla açılmasına yol açabilir: yapılandırmalar reset düğmesi için farklı bir GPIO kullanır,
    bu yüzden düğme sürekli basılı görünür.

## B.5 WiFi ve ROS2 PC'sine bağlanma

### ESP32 etkinlik LED'i ne anlatıyor

| LED | Anlamı |
|---|---|
| Sürekli yanıyor | AP modu: ESP32, kurulum için kendi `KAIA.AI` WiFi erişim noktasını çalıştırıyor |
| Yavaş yanıp sönüyor, saniyede bir | WiFi ağınıza bağlanıyor |
| Çok yavaş yanıp sönüyor, 20 saniyede bir | WiFi'a bağlı, ROS2 PC'sine bağlanıyor |
| Hızlı yanıp sönüyor | ROS2 PC'sine bağlı |

### WiFi yapılandırması nasıl sıfırlanır

WiFi adınızı ve parolanızı ya da PC'nizin IP adresini yeniden girmek için:

1. ESP32'yi besleyin (USB veya pil).
2. ESP32'nin reset (EN) düğmesine basın.
3. Bir saniye içinde BOOT'a basıp basılı tutun. LED çok hızlı yanıp söner.
4. LED sürekli yanana kadar BOOT'u basılı tutmaya devam edin.
5. BOOT'u bırakın. ESP32, AP (WiFi yapılandırma) modunda yeniden başlar.
6. Telefonunuzu veya PC'nizi `KAIA.AI` WiFi ağına bağlayın, `http://192.168.4.1` adresini açın,
   ayarlarınızı girin ve **Connect**'e tıklayın. Connect ayarları kaydeder ve ESP32'yi yeniden
   başlatır; ayrı bir Save düğmesi yoktur.

!!! tip
    `KAIA.AI` ağına bağlıyken ESP32'nin neyi kaydettiğini `http://192.168.4.1/network.yaml` (WiFi
    ayarları) ve `http://192.168.4.1/config.yaml` (kart yapılandırması) adreslerinden kontrol
    edebilirsiniz ([forum #93](https://github.com/makerspet/support/discussions/93)).

### ESP32 WiFi'a bağlanmıyor

- Girdiğiniz WiFi adını ve parolasını kontrol edin.
- WiFi ağınız **2.4 GHz** olmalı; ESP32, 5 GHz'i desteklemez.
- ESP32'nin reset (EN) düğmesine basın. WiFi doğru yapılandırılmışsa bu çoğu zaman işe yarar.
- Kartınız için doğru `config.yaml` dosyasını yüklediğinizden emin olun (bir sonraki başlığa bakın).
- WiFi yapılandırmasını sıfırlayın (yukarıda) ve ayarlarınızı yeniden girin.

### ESP32 her açılışta WiFi kurulumunu başlatıyor: "BOOT button pressed"

ESP32 hiçbir zaman WiFi ağınıza katılmaz. Bunun yerine her açılışta, siz düğmeye dokunmadığınız halde
Serial Monitor BOOT düğmesini basılı gösterir ve ESP32 `KAIA.AI` kurulum erişim noktasını başlatır:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

BOOT düğmesi neredeyse kesinlikle sağlamdır. Sketch verilerinde kartınız için yanlış `config.yaml`
vardır. Firmware'in desteklediği kartlar BOOT düğmesi için farklı GPIO pinleri kullanır. Başka bir
kart için yazılmış bir yapılandırma, kartınızın kullanmadığı bir pini gösterir ve firmware o pini
basılı tutulan bir düğme olarak okur.

Düzeltmek için kartınıza uyan yapılandırmayı sketch verileri olarak yükleyin (Bölüm 3). Kitteki
Maker's Pet BDC-30P sürücü kartı ve Maker's Pet ESP32-E 30 pinli modül için bu, varsayılan
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml)
dosyasıdır.

### ESP32 WiFi'a bağlanıyor ama ROS2 PC'sine bağlanmıyor

Serial Monitor `success` olmadan sürekli `Connecting to Micro-ROS agent ...` yazdırır.

- `kaiaai/kaiaai:iron` konteynerinin çalıştığından ve içinde
  `ros2 launch kaiaai_bringup physical.launch.py` komutunu başlattığınızdan emin olun.
- Robotun ve PC'nin aynı yerel WiFi ağında olduğundan emin olun.
- Kafe, restoran ve üniversite WiFi ağları çoğu zaman cihazların birbiriyle konuşmasını engeller
  ("client isolation", istemci yalıtımı). Telefonunuzun erişim noktasıyla test edin
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- PC'nizin güvenlik duvarının gelen yerel bağlantıları kabul ettiğinden emin olun.
- Antivirüsünüzü devre dışı bırakmayı deneyin. (Avast, Aralık 2025'te bu portları engellemeye
  başladı.)
- PC'nizin IP adresinin değişip değişmediğini kontrol edin. Değiştiyse WiFi yapılandırmasını
  sıfırlayın ve yeni adresi girin.

- Son çare olarak, `docker run` komutunda yayımlanan portları PC'nizin IPv4 adresine bağlayın. Bu,
  robota ping atabilen bir Windows kullanıcısının sorununu çözdü
  ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Sık CRC hataları veya "message(s) lost"

ROS2 çıktısında sık görülen `RESULT_CRC_ERROR` ve `N message(s) lost` satırları (ve RViz'deki
"queue full" takılmaları) neredeyse her zaman LiDAR arızası değil, düşen WiFi paketleri anlamına
gelir.

- Robotu ve PC'yi WiFi yönlendiricisine yakın tutun.
- Ayrı bir 2.4 GHz ağ kullanın ve robot çalışırken yoğun WiFi kullanımından kaçının: video akışı,
  büyük indirmeler, bulut eşitleme (örneğin OneDrive).
- PC'nin CPU'sunun veya belleğinin yetersiz kalmadığını ve pilin zayıf olmadığını kontrol edin.
- ESP32'nin PCB antenini üstte ve altta bakırdan ve diğer kartlardan birkaç santimetre uzak tutun;
  anten/USB ucu dışarıya baksın. ESP32'yi LiDAR ile ana kart arasına sıkıştırmayın. Anteni kart
  kenarından dışarı taşan bir modülü tercih edin.
- Sorun yalnızca bir robotta oluyorsa çalıştığı bilinen bir ESP32 deneyin. Bazı modüllerin yayını
  zayıftır ([forum #47](https://github.com/makerspet/support/discussions/47)).

### Serial Monitor'de Micro-ROS hataları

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

ESP32'nin reset (EN) düğmesine basın.

## B.6 PC'de Docker ve ROS2

### `docker run` veya `docker pull` başarısız oluyor: "error during connect"

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Docker motoru çalışmıyor. Docker Desktop'ı başlatın ve tekrar deneyin.

### `docker run` başarısız oluyor: "Ports are not available"

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Windows PC'nizi yeniden başlatın.

### `docker run` başarısız oluyor: container name "/makerspet" is already in use

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Geçen seferden kalan bir `makerspet` konteyneri hâlâ çalışıyor. Onu durdurun ve `docker run`'ı
yeniden çalıştırın:

```
docker container stop makerspet
```

Bunu önlemek için işiniz bittiğinde PowerShell penceresini kapatmakla yetinmeyin, konteynerin tüm
terminallerinden çıkın.

### RViz veya başka bir GUI açılmıyor: "could not connect to display"

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

Windows'ta herhangi bir GUI'yi başlatmadan önce X sunucusunu başlatın. Ubuntu'da Windows komutunu
değil, Ubuntu için olan `docker run` komutunu (Bölüm 8) kullandığınızı kontrol edin.

### X11'i çalıştıramıyorum: GUI'leri VNC üzerinden görüntüleyin

VNC kullanın (örneğin Mac'te XQuartz yerine); TigerVNC ve Xfce imajda mevcut. Konteyneri ve VNC
sunucusunu başlatın, sonra bir VNC görüntüleyiciyi `localhost:5901` adresine yönlendirin:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Bir ROS2 komutu Ctrl-C'den sonra bile kapanmıyor

Konteynerdeki başka bir Bash penceresinden işlemleri `ps -al` ile listeleyin ve takılan `ros2` ve
`python3` işlemlerini PID'leriyle (burada 334 ve 272) `kill` edin:

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Windows WSL2 kurulumu başarısız oluyor

Microsoft'un [WSL kurulum talimatlarını](https://learn.microsoft.com/en-us/windows/wsl/install)
ve [WSL sorun giderme sayfasını](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
izleyin. Son çare olarak Ubuntu'yu bir sanal makinede çalıştırın (Ek A); ROS2 yavaş çalışacaktır.

### Konteyneri yeniden başlattığımda değişikliklerimi nasıl korurum?

İmajdan oluşturulan yeni bir konteyner, eskisinin içinde yapılan değişiklikleri kaybeder. Çalışan
konteyneri imaja commit edin; PC'nizin dışına yedeklemek için kendi Docker Hub deponuza push edin:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Jazzy imajı için `kaiaai/kaiaai:jazzy` kullanın.

!!! warning
    WiFi bilgileriniz gibi gizli bilgiler içeren bir imajı commit etmeyin veya yayımlamayın.


### Tek PC'den birden fazla robot çalıştırmak

En basiti: her robot için kendi `--name` değerine ve host UDP portuna sahip bir Docker konteyneri.
Her robotun WiFi yapılandırmasını kendi portuna yönlendirin:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Gerçek topic namespace'leri için Turtlebot3 tarzında `/ros_ws/src/makerspet_mini/config` içindeki
YAML dosyalarını düzenleyin (örneğin
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)). Jazzy
imajında her konteyner kendi ağını alır, bu yüzden `--ipc=host` gerekmez.

### ROS2 tarafını Raspberry Pi'de (ARM64) çalıştırmak

Docker imajı yalnızca x86-64 içindir; bu yüzden Raspberry Pi gibi bir ARM64 kartta ROS2'yi doğrudan
kurun:

1. Pi'ye Ubuntu 22.04 kurun.
2. ROS2 Iron'u
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   ile kurun (ya da resmi ROS2 Iron Ubuntu talimatlarını izleyin).
3. Kaia.ai eklentilerini
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh)
   ile kurun.

ROS2 Jazzy için Ubuntu 24.04'ü
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
ve [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh)
ile kullanın.

!!! note
    Kitteki robotun üzerinde Raspberry Pi yoktur; Pi yalnızca PC'nin yerini alır.

## B.7 LiDAR

Sırayla kontrol edin: LiDAR dönüyor mu, ESP32 verisini yakalıyor mu, veri ROS2'ye ulaşıyor mu.

### LiDAR dönmüyor

LiDAR, robot ROS2 PC'sine bağlandığında dönmeye başlamalıdır. Dönmüyorsa:

- LiDAR kablolamasını kontrol edin.
- Modelinizin [desteklenen LiDAR modelleri listesinde](https://github.com/kaiaai/kaiaai) olduğunu
  kontrol edin.
- Firmware'in ve ROS2'nin ikisinin de modelinize göre yapılandırıldığından emin olun (aşağıya
  bakın). İkisinin de varsayılanı LDROBOT LD14P'dir.

### ESP32'nin LiDAR verisini yakaladığını kontrol edin

LiDAR dönerken Serial Monitor'deki telemetriyi izleyin. **LiDAR RPM sıfır olmamalıdır:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00`, ESP32'nin LiDAR verisi almadığı anlamına gelir. Kablolamayı ve model
yapılandırmasını kontrol edin.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Birbirine benzeyen modeller her zaman uyumlu değildir. LDROBOT LD14 (LD14P değil) kullanan bir
    kullanıcı `LiDAR RPM 0.00` gördü ve RViz'de tarama yoktu; LD14P sorunu çözdü
    ([forum #62](https://github.com/makerspet/support/discussions/62)).

### LiDAR verisinin ROS2'ye ulaştığını kontrol edin

RViz'i başlatın:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Canlı LiDAR noktalarını görmelisiniz. Görmüyorsanız ROS2 terminal çıktısını okuyun:

- Yazdırılan LiDAR modelini (`LDS model ...`) kontrol edin. Sizinki değilse ROS2 tarafı yanlış
  yapılandırılmıştır (aşağıya bakın).
- CRC hatalarına ve "message(s) lost" satırlarına bakın. Bunlara güvenilmez WiFi (B.5) yol açar;
  ROS2 yapılandırmasındaki yanlış bir LiDAR modeli de yol açabilir.

![Beklenen LiDAR modeli yazdırılıyor; "message(s) lost" düşen WiFi paketleri demektir. Forum #25'ten.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### LD14P dışında bir LiDAR kullanmak

Modeli **iki** yerde değiştirin:

1. **Firmware.** `config.yaml` dosyasının `lidar:` bölümünde sizinki dışındaki tüm `model:`
   satırlarını yorum satırına çevirin, ardından sketch verilerini yeniden yükleyin. Açılışta Serial
   Monitor `LIDAR model` ve modelinizi yazdırmalıdır.
2. **ROS2.** Konteynerde `/ros_ws/src/makerspet_mini/config/telem.yaml` içindeki `lidar_model`
   değerini ayarlayın (örneğin `3IROBOTIX-DELTA-2G`). Değişikliği korumak için konteyneri commit edin
   (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25).) Kablolama kılavuzları (İngilizce):

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![BDC-30P LiDAR portuna bağlanmış Delta-2G. Forum #25'ten.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![LDS02RR konnektör pin dizilimi. Forum #45'ten.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Delta-2G'nin TX çıkışı 3.3 V değil, 5 V verir. TX'e seri bir direnç (100 Ω ile 10 kΩ arası)
    koyabilirsiniz ([forum #25](https://github.com/makerspet/support/discussions/25)).

### LDS02RR için daha ucuz bir kendin yap adaptörü

Resmi LDS02RR adaptörünün kargosu çok pahalıysa LiDAR motorunu,
[LDS02RR-ADPT-V030 şemasına](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf)
göre bağlanmış bir TB6612FNG ile sürün. Konnektörün yeri ürün fotoğraflarında (ve yukarıdaki,
[forum #45](https://github.com/makerspet/support/discussions/45)'ten alınan pin diziliminde)
görülüyor; bu yüzden gövdeyi açmanız gerekmez. Adaptörün üretim (CAM/CPL) dosyaları artık
yayımlanmıyor.

### LiDAR UART'ı için hangi ESP32 pinleri? (ESP32-S3, WROVER)

- **ESP32-S3:** GPIO17 (TX) ve GPIO18 (RX) üzerinde donanım seri portu 1.
- **ESP32-WROVER:** GPIO16 ve GPIO17, PSRAM için ayrılmıştır. LiDAR TX/RX'i GPIO32/33'e taşıyın.

LiDAR hızına ulaşmadan kapanıyorsa (motor RPM hatası), hızlanmasına zaman tanımak için
`scan_rpm_err_thresh` değerini artırın.

## B.8 Haritalama ve navigasyon

### Önce ortamınızı hazırlayın

- LiDAR'ın algılayamadığı nesnelerin önünü kapatın (örneğin kartonla): siyah (yansıtmayan) ve saydam
  nesneler, lazer düzleminin altında kalan nesneler, seyrek ince tel örgü gibi çok ince nesneler,
  aynalar ve çok yansıtıcı nesneler, yakın kızılötesi yönünden zengin ışıkla (güneş ışığı, akkor
  ampuller) aydınlanan nesneler.
- Robot kalın halıların veya yaklaşık 5 mm'den (1/5″) yüksek eşiklerin üzerinden geçemez.
- Haritalama sırasında ortamı sabit tutun; kapıları açıp kapamayın.
- Ortalığı toplayın ve engeller arasında bolca boşluk bırakın.
- Rampaların önünü kapatın. Eğimli zemin LiDAR'ın lazer düzlemini eğer ve haritayı bozar.

### "Goal Failed" hataları

Robot güvenli bir yol bulamıyor; genellikle engeller birbirine çok yakın olduğu için. Engele
değmese bile, engelin çok yakınından geçen bir yolu reddeder.

- Temiz bir haritanız olduğundan emin olun.
- Engelleri kaldırın, kalanların arasında bolca boşluk bırakın.

![Temiz bir harita.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Yavaş bir PC de navigasyonu başarısız kılabilir.
`Transform data too old when converting from odom to map` gibi hatalar, odometri işlemenin çok uzun
sürdüğü anlamına gelir. Ağır programları kapatın ya da daha hızlı bir PC kullanın.

Hız, inflation radius (robotun engellerden ne kadar uzak durduğu) ve diğer ayarlar konteynerde
`/ros_ws/src/makerspet_mini/config/navigation.yaml` dosyasındadır
([GitHub'da](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). İnce
ayar için "ROS2 Nav2 tuning" diye aratın; daha iyi değerler bulursanız lütfen forumda paylaşın.

!!! note
    Robotun boyutunu değiştirdiyseniz (kendi tasarımınız), bunu firmware'in `config.yaml` dosyasında,
    URDF'de ve muhtemelen `navigation.yaml` dosyasında güncelleyin
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### Harita çarpık veya bozuk

Haritalamayı yavaş yapın, hem düz giderken hem dönerken; hızlı hareket SLAM'in haritayı fena halde
çarpıtmasına yol açar. Önce sensörleri `ros2 launch kaiaai_bringup monitor_robot.launch.py` ile
kontrol edin, sonra teleop ile sürerek haritayı çıkarın. Basit bir odayla (ortada tek engel)
başlayın.

Harita özellikle robot hareket ederken bozuluyorsa enkoder kalibrasyonunu da kontrol edin (sonraki
başlık).

### Harita bozuluyor veya robot haritanın dışına çıkıyor (enkoder kalibrasyonu)

Gerçek tekerlek hızı büyük olasılıkla komut verilen hızla uyuşmuyor; genellikle `config.yaml`
içindeki enkoder PPR'si (devir başına darbe) yanlış olduğu için.

1. Canlı değerleri okuyun:

        ros2 param get /pet motor.encoder.ppr

    Şunlar da işe yarar: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` ve `base.wheel.track`.

2. Tekerleğin tam bir turundaki enkoder tiklerini sayın ve 4'e bölün. Firmware, quadrature kenarları
   için yapılandırılan PPR'yi 4 ile çarpar; bu yüzden 1× değerini girin.
3. Doğru PPR'yi ve motorun gerçekten ulaşabileceği bir Max RPM değerini ayarlayın, ardından sketch
   verilerini yeniden yükleyin.


### Robot düz giderken tarama veya harita yana kayıyor

Robot düz giderken tarama veya harita robotla birlikte kayıyor ama dönüşler doğru görünüyorsa (ve
odometri kalibre edilmişse), LiDAR URDF çerçevesine göre döndürülmüş monte edilmiştir. Lazer
eklemindeki `rpy` değerine uygun yaw ofsetini ekleyin; 180 derece ters monte edilmiş bir LiDAR için
3.14 rad ekleyin.

### Robot navigasyon sırasında çok yavaş hareket ediyor

Navigasyon hızını teleop değil, Nav2 kontrolcüsü belirler. `navigation.yaml` içinde,
`controller_server` bölümünde, `FollowPath` altında:

- `max_vel_x`: m/s cinsinden en yüksek ileri hız (varsayılan 0.22), asıl ayar budur. Kademeli
  olarak artırın, örneğin 0.30'a, ve `max_speed_xy` değerini de aynı yapın.
- `max_vel_theta`: rad/s cinsinden en yüksek dönüş hızı (varsayılan 1.0).
- `acc_lim_x` ve `acc_lim_theta`: hedef hıza daha çabuk ulaşmak için isteğe bağlı olarak artırın.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml),
yürüyen aksam sınırını `max_lin_vel: 0.4` m/s ve `max_ang_vel: 7.72` rad/s olarak verir (200 RPM'lik
motor için, %90'a düşürülmüş); bu yüzden `max_vel_x` değerini 0.4'ün rahatça altında tutun. Yüksek
hız planlayıcıya tepki vermek için daha az zaman bırakır; değerleri küçük adımlarla artırın ve test
edin.

Düzenledikten sonra navigasyon launch'ını yeniden başlatın. Değişikliği korumak için konteyneri,
çalıştırdığınız imajın etiketiyle commit edin:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Robot tıkırtı sesi çıkarıyor

Parçaları 3D yazıcıda bastıysanız denge makarası için slicer'ınızda **Seam Position**'ı
(dikiş konumu) **Random** yapın; yoksa dikiş tıkırtıya yol açabilir. Aynısını tekerlekler için de
yapın; yoksa robot hafifçe yalpalayabilir (Ek D).

## B.9 Örnek Serial Monitor çıktısı

### Sağlıklı açılış: WiFi'a ve ROS2 PC'sine bağlı

Reset sonrası çalışan bir robot (boot ROM satırları çıkarılmıştır):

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

Bu çıktı pil kapalıyken USB gücüyle alındı; gerilimin yaklaşık 1 V ve LiDAR RPM'in sıfır olması bu
yüzden. Pil açıkken kendi pil geriliminizi ve sıfırdan farklı bir LiDAR RPM görmeyi bekleyin (B.7).

Nerede durduğu size nereye bakacağınızı söyler:

- `Setting up WiFi KAIA.AI; browse to http://192.168.4.1` satırında duruyorsa: WiFi kurulum modu.
  `KAIA.AI` ağına bağlanın ve yapılandırın (B.5).
- `Connecting to WiFi ...` satırını tekrarlıyorsa: "ESP32 WiFi'a bağlanmıyor" başlığına bakın (B.5).
- `Connecting to Micro-ROS agent ...` satırını tekrarlıyorsa: "ESP32 WiFi'a bağlanıyor ama ROS2
  PC'sine bağlanmıyor" başlığına bakın (B.5).

### Firmware yüklendi ama sketch verileri yok

Kitteki ESP32-E şunu yazdırır:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Sketch verilerini yükleyin (Bölüm 3).
