# 7. Robotunuzu programlayın

Bu bölümde iki kısa Python programı yazıp çalıştıracaksınız:

- **En yakın nesneye dön.** Robot, 25 cm içindeki herhangi bir şeye doğru yerinde döner.
  Masanızın üstünde denemeye yetecek kadar küçük bir program.
- **Beni takip et.** Robot, önündeki en yakın nesneyi 40 cm uzakta kalarak takip eder. Yavaş
  yürüyün, ayaklarınızı takip etsin.

Her programı önce simülasyonda (Bölüm 6), ardından gerçek robotta denersiniz. Robotik teorisi
gerekmez: kodu kopyalar, çalıştırır ve robotu izlersiniz. Her programın ardından kısa bir açıklama
gelir.

## Bir robot programı robotla nasıl konuşur

Robot yazılımı ROS 2 üzerine kuruludur; ROS 2'de programlar adlandırılmış *topic*'ler üzerinden
mesaj alışverişi yapar. Programlarınız yalnızca ikisini kullanır:

- `/scan`: LiDAR'ın mesafe okumaları, saniyede yaklaşık beş tam tur.
- `/cmd_vel`: sürüş komutları, yani bir ileri hız ve bir dönüş hızı. Bölüm 3'teki klavyeyle
  teleop uygulaması da komutlarını buraya gönderir.

Her program `/scan`'i okur, nasıl hareket edeceğine karar verir ve `/cmd_vel`'e bir komut gönderir.
Aynı program simülasyonda da gerçek robotta da çalışır.

## Kodunuz için bir klasör hazırlayın

Robot yazılımı bir Docker konteynerinde çalışır ve içine kaydettiğiniz her şey konteyner
kapandığında kaybolur. Bunun yerine programlarınızı PC'nizde tutun ve klasörü konteynerle paylaşın.

1. `C:\robot_code` klasörünü oluşturun.
2. Simülasyon için konteyneri Bölüm 6'daki gibi, kod klasörü için bir `-v` seçeneği daha ekleyerek
   başlatın:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Konteynerin içinde `C:\robot_code`, `/root/code` olarak görünür.

<div class="page-break"></div>

3. İki programı da bu klasöre indirin:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/tr/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/tr/follow_me.py
    ```

    Programları bu bölümden kendiniz de yazabilirsiniz: her birini herhangi bir metin
    düzenleyiciyle, örneğin Not Defteri ile, dosya türü olarak **All files** (tüm dosyalar)
    seçerek `C:\robot_code` içine kaydedin.

!!! note "Ubuntu PC"
    Bölüm 8'deki Ubuntu `docker run` komutunu `-v ~/robot_code:/root/code` ekleyerek kullanın ve
    programlarınızı `~/robot_code` içinde tutun.

## Program 1: en yakın nesneye dön

### Simülasyonda deneyin

1. Birinci konteyner terminalinde simüle dünyayı başlatın:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. İkinci bir konteyner terminalinde kırmızı topu robotun 30 cm sağına yerleştirin:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    Robot `x = -2.0`, `y = -0.5` konumunda, `x` yönüne bakarak başlar. Nesneleri her zaman robotla
    çakışmayacak şekilde yerleştirin; robotun üstünde oluşturulan bir top robotu yerinden fırlatır.

3. Programı çalıştırın:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Robotun topa bakana kadar sağa dönmesini izleyin. Terminal robotun gördüğünü gösterir; `0`
   tam karşı anlamına gelir:

    ```
    en yakın: 0.17 m, açı   -1 derece
    ```

5. Gazebo penceresinde **T**'ye (translate, taşıma modu) basın, topu robotun yakınında başka bir
   yere sürükleyin ve robotun yeniden dönmesini izleyin. 25 cm'den uzaktaki her şey yok sayılır.
6. Programı durdurmak için **Ctrl+C**'ye basın. Program çıkmadan önce tekerlekleri durdurur.

### Program

```python
"""Yerinde dönerek 25 cm içindeki en yakın nesneye yönelir.

Robot yazılımının konteynerinde çalıştırın:  python3 face_closest.py
Ctrl+C ile durdurun.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metre: bundan uzaktaki her şeyi yok say
TURN_SPEED = 1.0     # saniyede radyan, en fazla
ON_TARGET = math.radians(5)  # yeterince yakın: dönmeyi bırak


def robot_angle(scan, i):
    """Tarama noktası i'nin robottan görülen açısı: 0 = tam karşı, + = sol, - = sağ.

    Robotun LiDAR'ı ters monte edilmiştir; bu yüzden açıları ters yönde ilerler ve
    arkadan başlar. 180 dereceden tarama açısını çıkarmak ikisini birden düzeltir.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 derece aralığına sar


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # MAX_DISTANCE içindeki en yakın geçerli noktayı bul.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'en yakın: {closest:.2f} m, açı {math.degrees(angle):4.0f} derece')
            if abs(angle) > ON_TARGET:
                # Ona doğru dön: pozitif açılarda sola, negatif açılarda sağa.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # boş bir Twist "dur" demektir


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C'yi kendimiz yakalıyoruz
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # çıkmadan önce tekerlekleri durdur
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Nasıl çalışır

- `on_scan`, `/scan` üzerinden her yeni LiDAR taraması geldiğinde çalışır.
- Döngü tüm mesafe okumalarını dolaşır ve 25 cm'nin altındaki en yakın okumayı tutar.
- `robot_angle`, okumanın taramadaki konumunu robotun çevresindeki bir açıya çevirir: `0` tam
  karşı, pozitif sol, negatif sağ.
- Nesne 5 dereceden fazla yandaysa robot ona doğru döner. Dönüş hızı açıyla birlikte büyür; bu
  yüzden robot hizalandıkça yavaşlar. `twist.angular.z` dönüş hızıdır.
- `/cmd_vel`'e boş bir `Twist` yayımlamak robotu durdurur.

### Robotta deneyin

1. Robotu Bölüm 3'teki gibi ilk kez çalıştırın; konteyneri kod klasörünü ekleyerek başlatın:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Ardından `ros2 launch kaiaai_bringup physical.launch.py` komutunu çalıştırın ve robotu açın.

2. Robotu masanıza, duvarlardan ve diğer nesnelerden uzağa koyun.
3. İkinci bir konteyner terminalinde `python3 /root/code/face_closest.py` komutunu çalıştırın.
4. Elinizi veya bardak gibi küçük bir nesneyi robottan yaklaşık 15–20 cm uzakta tutun ve
   çevresinde gezdirin. Robot ona doğru döner. Robotun sol önüne bir bardak konduğunda çıktı
   şöyle görünür:

    ```
    en yakın: 0.14 m, açı   52 derece
    en yakın: 0.14 m, açı   52 derece
    ...
    en yakın: 0.14 m, açı   -2 derece
    ```

    Bardak 52 derece solda başlar; robot ona döndüğünde açı yaklaşık 0'a düşer ve robot durur.

    ![Robot bardağa doğru döndü. Dizüstü bilgisayar RViz'de canlı LiDAR taramasını gösteriyor.](frames/robot_faces_cup.jpg)



!!! tip "Ön taraf hangisi?"
    Robotun hareketlerine güvenmeden önce çıktıyı kontrol edin: robotun önünde tuttuğunuz bir
    nesne için yaklaşık `0 derece`, solunda yaklaşık `90`, sağında yaklaşık `-90` görmelisiniz.

## Program 2: beni takip et

### Simülasyonda deneyin

1. Robotun `x` yönüne bakarak başlangıç noktasına dönmesi için simülasyonu yeniden başlatın
   (`Ctrl+C`, ardından `world.launch.py`'yi yeniden başlatın).
2. Topu robotun 70 cm önüne yerleştirin:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Programı çalıştırın:

    ```
    python3 /root/code/follow_me.py
    ```

4. Robot topa doğru gider ve ondan yaklaşık 40 cm uzakta durur:

    ```
    takip: 0.40 m, açı    3 derece
    ```

5. Gazebo'da topu (**T**) biraz daha uzağa veya yana sürükleyin. Robot takip eder. Topu daha
   yakına sürüklerseniz robot geri gider.
6. Durdurmak için **Ctrl+C**'ye basın.

### Program

```python
"""Robotun önündeki en yakın nesneyi 40 cm mesafeyi koruyarak takip eder.

Robot yazılımının konteynerinde çalıştırın:  python3 follow_me.py
Ctrl+C ile durdurun.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metre: ne kadar geride kalınacak
SEE_DISTANCE = 1.00    # metre: bundan uzaktaki her şeyi yok say
SEE_ANGLE = math.radians(30)  # tam karşının her iki yanına 30 derece bak
MAX_SPEED = 0.15       # saniyede metre
MAX_TURN = 1.0         # saniyede radyan


def robot_angle(scan, i):
    """Tarama noktası i'nin robottan görülen açısı: 0 = tam karşı, + = sol, - = sağ.

    Robotun LiDAR'ı ters monte edilmiştir; bu yüzden açıları ters yönde ilerler ve
    arkadan başlar. 180 dereceden tarama açısını çıkarmak ikisini birden düzeltir.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # -180..180 derece aralığına sar


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Robotun önündeki konide en yakın noktayı bul.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'takip: {closest:.2f} m, açı {math.degrees(angle):4.0f} derece')
            # Aradaki mesafeyi kapatmak için ilerle (çok yakınsa geri git) ve hedefe doğru dön.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # görünürde bir şey yok: dur


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # Ctrl+C'yi kendimiz yakalıyoruz
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # çıkmadan önce tekerlekleri durdur
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Nasıl çalışır

- Robot yalnızca tam karşısındaki 60 derecelik bir koniye (`SEE_ANGLE`, her iki yana 30 derece) ve
  en fazla 1 m uzağa (`SEE_DISTANCE`) bakar. Bu konide en yakın olan neyse onu takip eder.
- İleri hız aradaki mesafeye bağlıdır: çok uzaksa ileri gider, çok yakınsa geri gider, 40 cm'de
  (`KEEP_DISTANCE`) yerinde durur. `twist.linear.x` ileri hızdır.
- Dönüş hızı, Program 1'deki gibi robotu nesneye doğru yönlendirir.
- Konide hiçbir şey yoksa robot durur.

### Robotta deneyin

1. Robotu Program 1'deki gibi ilk kez çalıştırın ve açık bir alanda yere koyun.
2. Robotun yaklaşık 60 cm önünde durun ve `python3 /root/code/follow_me.py` komutunu çalıştırın.
3. Yavaşça geri adım atın. Robot ayaklarınızı takip eder. Ona doğru adım atarsanız geri gider.
   Ayağımı robotun önünde gezdirdiğimde çıktı şöyleydi:

    ```
    takip: 0.66 m, açı   25 derece
    takip: 0.55 m, açı   -2 derece
    takip: 0.57 m, açı   30 derece
    takip: 0.37 m, açı   -4 derece
    takip: 0.29 m, açı    0 derece
    ```

    ![Robot ayağımı takip ediyor.](frames/robot_follows_foot.jpg)

4. Durdurmak için **Ctrl+C**'ye basın.

!!! warning
    Alanı boş tutun, yavaş başlayın ve bir elinizi **Ctrl+C**'nin yakınında tutun. Robot önündeki
    en yakın şeyi takip eder; bu siz değil, bir sandalye ayağı olabilir.

## Kendinize göre uyarlayın

Her ayar, programların başında adı olan bir değerdir. Birini değiştirin, dosyayı kaydedin ve
programı yeniden çalıştırın:

- **En yakın nesneye dön:** 50 cm'ye kadar uzaktaki nesnelere tepki vermek için
  `MAX_DISTANCE = 0.5` yapın.
- **Beni takip et:** daha geride durmak için `KEEP_DISTANCE = 0.6` yapın veya sandalye ayağını
  yakalama olasılığı daha düşük, daha dar bir görüş için `SEE_ANGLE = math.radians(15)` yapın.
- **Hız:** daha yumuşak hareketler için `TURN_SPEED`, `MAX_SPEED` veya `MAX_TURN` değerini düşürün.

`MAX_SPEED` değerini robotun yaklaşık 0.4 m/s olan en yüksek hızının epey altında tutun.

## Robotunuzu bir yapay zekâ asistanı sürsün

PC'nizde komut çalıştırabilen bir yapay zekâ kodlama asistanı, örneğin Claude Code, robotu aynı
konteyner üzerinden kontrol edebilir: LiDAR taramasına bakar, programlarınızı çalıştırır ve sürüş
komutları gönderir; hepsini sade bir dille yazılmış isteklerden yapar. Bu bölümdeki programlar
gerçek bir robotta böyle test edildi.

1. PC'nizde terminal komutları çalıştırabilen bir yapay zekâ kodlama asistanı kurun.
2. `makerspet` konteyneri çalışır ve robot bağlı olsun diye robotu Bölüm 3'teki gibi ilk kez
   çalıştırın.
3. İlk mesajınızda asistana ihtiyaç duyduğu bilgileri ve güvenlik kurallarınızı verin:

    ```
    Robotumun yazılımı makerspet adlı bir Docker konteynerinde çalışıyor ve robot bağlı.
    Komutları içinde şununla çalıştır: docker exec makerspet bash -lc "<komut>"
    LiDAR taraması /scan üzerinde; sürüş komutları /cmd_vel'e gider (geometry_msgs/Twist).
    Tarama açıları aynalanmış: robotun çevresindeki açı, 180 dereceden tarama açısının çıkarılmasıyla bulunur.
    Kurallar: hareket ettirmeden önce bak, hızı 0.15 m/s'nin altında tut, her hareketi 15 saniyeyle sınırla
    ve her zaman /cmd_vel'e sıfır bir Twist yayımlayarak bitir.
    Önce bana robotun 50 cm içinde ne gördüğünü söyle.
    ```

4. Ardından istediğinizi isteyin, örneğin:
    - "Robotun yanına bir bardak koydum. Nerede?"
    - "face_closest.py dosyasını konteynere kopyala ve 15 saniye çalıştır."
    - "Ayağımı robotun önüne koydum. 10 saniye boyunca ayağımı takip etsin."

!!! warning
    Yapay zekâ asistanları hata yapar. Her komutu onaylamadan önce gözden geçirin, robotu yerde ve
    kenarlardan uzakta tutun ve bir elinizi açma/kapama anahtarının yakınında tutun.
