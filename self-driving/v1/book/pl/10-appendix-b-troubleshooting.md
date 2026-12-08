# Dodatek B. Rozwiązywanie problemów i FAQ

Najczęstsze problemy, uporządkowane według objawów. Najnowsza wersja jest na
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Wskazówek szukaj w dwóch miejscach:

- **ESP32.** Podłącz go przez USB, otwórz Serial Monitor (monitor portu szeregowego) w Arduino
  z prędkością 115200 baud i naciśnij EN (reset). Firmware wypisuje swoją konfigurację, postęp
  łączenia i telemetrię (zob. B.9).
- **ROS 2.** Czytaj wyjście w powłoce, w której go uruchomiono.

## B.1 Gdzie szukać pomocy

Jeśli ten dodatek nie opisuje twojego problemu, zapytaj:

- Na forum wsparcia: [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions).
- Na [serwerze Discord Maker's Pet](https://discord.gg/3y2JKz5T25).

Dołącz wyjście z Serial Monitor, pełne wyjście ROS 2, dokładne polecenie `docker run`, opis systemu
(Windows z WSL, Ubuntu, maszyna wirtualna) i zdjęcia okablowania. Przy problemach z nawigacją dodaj
nagranie ekranu z RViz i terminalem oraz nagrane telefonem wideo z robotem.

## B.2 Zasilanie i baterie

### Baterie podłączone, ale brak zasilania

- Sprawdź włącznik ON/OFF na płytce.
- Sprawdź, czy przewody baterii są we właściwych złączach śrubowych i mają dobry kontakt. Zmierz
  napięcie na złączach zasilania płytki.
- Sprawdź polaryzację. **Odwrotna polaryzacja spali płytkę.**
- Poruszaj bateriami w koszyku. Zmierz każdą baterię i napięcie na złączach koszyka.
- Sprawdź, czy dioda zasilania ESP32 świeci, gdy włącznik jest w pozycji ON.

### Czy mogę użyć ogniw Li-Ion 18650 zamiast 6×AA?

Płytka BDC-30P jest zaprojektowana do baterii alkalicznych i **nie ma na pokładzie żadnej
ochrony** dla ogniw akumulatorowych. Jeśli mimo to ich używasz, na podstawie 120 mm mieści się
koszyk na dwa ogniwa 18650:

- Używaj ogniw **z zabezpieczeniem**, połączonych szeregowo (przed zwarciem, przeciążeniem
  prądowym, przeładowaniem, nadmiernym rozładowaniem itd.).
- Do ładowania wyjmuj ogniwa i ładuj je we własnej ładowarce.
- Robot pobiera do około 3 A w sposób ciągły i do około 5 A szczytowo; typowy pobór jest znacznie
  niższy (zob. [Pobór prądu](#power-consumption)).

Zamontuj tylne dystanse w zewnętrznych zapasowych otworach podstawy, za koszykiem przykręć
ogranicznik koszyka dwiema śrubami M3 z łbem stożkowym i użyj szerszego pierścienia LiDAR-u,
pasującego do położenia tylnych dystansów.

!!! warning
    Używasz ogniw akumulatorowych na własne ryzyko.

!!! tip
    Jeśli koszyk na ogniwa 18650 uderza w dystanse LiDAR-u, porównaj montaż ze zdjęciem modyfikacji
    18650 w rozdziale 1: tylne dystanse idą w zewnętrzne zapasowe otwory podstawy.

### Jakie napięcie baterii napędza silniki? (Vbat, Vmot, JP2)

Płytka **podwyższa** napięcie baterii (Vbat) do napięcia silników (Vmot) z zapasem około 2 V:

- Dla Vmot 12 V (zworka JP2 zwarta, domyślnie) Vbat musi wynosić około 6–10 V. Pakiet LiPo 3S
  (11.1 V) nie będzie działał niezawodnie; użyj pakietu 2S (około 7.4 V).
- Dla Vmot 24 V (JP2 rozwarta) Vbat może wynosić około 6–21 V.

JP2 wybiera napięcie wyjściowe Vmot; nie podaje na silniki surowego napięcia baterii.

### Pobór prądu {: #power-consumption }

Zmierzone z baterią 9 V, ESP32 połączonym z komputerem z ROS 2 przez WiFi (USB odłączone),
działającym LiDAR-em LDROBOT LD14P i dwoma silnikami N20 12 V, firmware 0.8.0-iron:

| Warunki | Prąd z baterii |
|---|---|
| Oba silniki wyłączone | około 240 mA |
| Oba silniki na pełnej mocy, obracają się swobodnie | około 430–450 mA |

## B.3 Silniki i enkodery

### Silnik się nie obraca albo zachowuje się dziwnie

Zacznij od mechaniki i okablowania:

- Upewnij się, że wypustka dystansu płytki nie dotyka silnika (zob. rysunek). Zablokowany silnik
  może się spalić.
- Sprawdź, czy włącznik jest w pozycji ON, a baterie są podłączone i świeże.
- **Dokładnie sprawdź połączenia silników**, to najczęstszy problem:
    - Obudowa złącza silnika może zsunąć się w górę z pinów. Wciśnij ją z powrotem do końca.
    - Upewnij się, że przewody silnika idą do właściwych złączy śrubowych.
    - Przewód w złączu śrubowym może się urwać albo nie mieć kontaktu. Postępuj według rozdziału 1,
      aby połączenia były pewne.
- Sprawdź zieloną diodę na każdym silniku. Jeśli nie świeci, enkoder nie ma zasilania: sprawdź
  baterię, włącznik i połączenia kabli na obu końcach.
- Nie dopuść do przekładni zanieczyszczeń; mogą zablokować zębatki i spalić silnik.
- Nie dokręcaj za mocno śrub silnika. Wygięty plastik (także podstawa) może zahaczać o zębatki lub
  tarczę enkodera i spalić silnik.
- Delikatnie obróć magnes, aby obrócić wałek silnika. Powinien obracać się swobodnie; jeśli nie,
  silnik lub jego przekładnia mogą być zablokowane.
- Wygięte czujniki enkodera mogą dotykać koła enkodera. Odegnij je i sprawdź, czy magnes obraca się
  swobodnie.

![Wypustka dystansu nie może dotykać silnika, tak jak tutaj.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)

Potem przetestuj: uruchom teleoperację w ROS 2 i naciśnij **W**, aby silniki obróciły się do
przodu.

### Silnik w ogóle się nie rusza

- Sprawdź, czy kable nie blokują magnesu enkodera.
- Sprawdź, czy żaden silnik nie jest zablokowany mechanicznie.
- Sprawdź, czy przewody M1 i M2 są pewnie podłączone do płytki.
- Sprawdź, czy baterie są świeże.

### Jeden silnik działa, drugi nie

Zamień oba silniki miejscami (zob. rozdział 1). Jeśli problem przechodzi razem z silnikiem, winny
jest silnik lub jego kabel; jeśli zostaje po tej samej stronie, sprawdź połączenia płytki po tej
stronie.

### Silnik kręci się z pełną prędkością w jedną stronę bez względu na polecenie

Jazda do przodu, do tyłu i zatrzymanie dają ten sam efekt.

- Zamień przewody enkodera ENCA i ENCB tego silnika.
- Sprawdź, czy oba przewody enkodera są pewnie podłączone.

### Silnik kręci się tylko z pełną prędkością, ale zmienia kierunek

Prawdopodobnie przewód enkodera ma słaby kontakt, przy płytce albo przy silniku.

### Oba silniki obracają się z jedną stałą prędkością, a wielokrotne naciskanie klawisza jej nie zmienia

Zwykle chodzi o okablowanie silników. Spróbuj zamienić M+ i M− lub ENCA i ENCB (albo jedno i drugie)
([forum #63](https://github.com/makerspet/support/discussions/63)).

### Silnik obraca się w złą stronę, ale poza tym reaguje poprawnie

Zamień przewody ENCA i ENCB tego silnika, a potem zamień jego przewody M1 i M2.

### Silnik obraca się nierówno

- Sprawdź, czy połączenia przewodów nie są niepewne.
- Z silnikami innych producentów (nie od Maker's Pet) może być potrzebne dostrojenie
  współczynników PID silnika w `config.yaml`.

### Silnik gwałtownie zmienia prędkość

Sprawdź luty na płytce enkodera silnika i przylutuj ponownie luźne elementy.

![Źle przylutowany czujnik Halla na płytce enkodera N20.](yt:jNF1pKFe9b8@0:02)

### Silnik kręci się z pełną prędkością po włączeniu, zanim połączy się WiFi

Niektóre piny GPIO ESP32 sterujące driverem silnika są nieustalone lub przechodzą w stan HIGH
podczas startu albo resetu, przez co silnik kręci się z pełną prędkością, dopóki firmware nie
przejmie kontroli. To nie jest błąd okablowania. Ustaw te piny w stan LOW poleceniem
`digitalWrite(pin, LOW);` na samym początku `setup()`.

### Mój silnik nie chce się kręcić, zmienić prędkości ani zatrzymać (zewnętrzny driver silnika)

Z osobną płytką drivera silnika firmware steruje wejściami IN1/IN2 drivera sygnałem PWM.
TB6612FNG, DRV8871, DRV8833, DRV8835 i L298N działają. Potrzebne są dwie rzeczy:

1. **Trzymaj piny enable drivera w stanie HIGH**, inaczej silnik się nie ruszy. W TB6612FNG
   podciągnij PWMA, PWMB i STBY do stanu wysokiego; w L298N piny ENA i ENB (zworkami na płytce lub
   do 5 V). Albo podłącz je na stałe do stanu wysokiego, albo dodaj `digitalWrite(PWMA, HIGH);`
   (i tak dalej) na początku `setup()`.
2. **Ustaw typ drivera w `config.yaml`** (`IN1_IN2` dla tych driverów) i przypisz piny GPIO
   każdego silnika. Jeśli koło kręci się w złą stronę albo nie chce się zatrzymać, zamień `in1`/`in2`
   tego silnika albo `a`/`b` jego enkodera.

Zobacz [przykład z TB6612FNG](https://makerspet.com/blog/connect-tb6612fng-motor-driver-to-esp32/),
schemat poniżej ([forum #24](https://github.com/makerspet/support/discussions/24)) i
[opis pliku konfiguracyjnego](https://blog.kaia.ai/kaiaai-configuration-file). Wybierz dowolne
piny GPIO w granicach ograniczeń ESP32
([ESP32](https://makerspet.com/blog/esp32-gpio-limitations/),
[ESP32-S3](https://makerspet.com/blog/esp32-s3-gpio-limitations/)).
L298N podłączony w ten sposób działa z niezmienionym firmware'em i `config.yaml`
([forum #77](https://github.com/makerspet/support/discussions/77)).

![Podłączenie TB6612FNG do 30-pinowego ESP32; numery GPIO są przykładowe. Z forum #24.](https://github.com/user-attachments/assets/0395445f-7f0d-4343-aa1d-14720904130f)

### Silnik BLDC z wbudowanym sterownikiem (typu ESC, wyjście FG)

Pięcioprzewodowe silniki BLDC „typu ESC” mają wbudowany driver, więc zewnętrzny ESC nie jest
potrzebny. W `config.yaml` ustaw `motor.driver.type: PWM_CW` i `motor.encoder.type: FG`, a potem
przypisz piny GPIO FG, PWM i CW dla każdej strony.

- FG podaje tylko prędkość, bez kierunku; kierunek wynika z wejścia CW/CCW.
- PID potrzebuje około 1000 PPR. Sygnał FG o małej liczbie impulsów na obrót sprawia, że
  sterowanie przy małych prędkościach jest nerwowe.

!!! warning
    Wejścia PWM i CW silnika BLDC mogą być wewnętrznie podciągnięte do 12 V lub 24 V, co uszkodzi
    ESP32. Użyj konwertera poziomów logicznych.

### Czy mogę użyć IMU (BNO055, MPU6050) zamiast enkoderów kół?

Nie. Nie ma wbudowanej obsługi IMU, a PID silnika potrzebuje enkoderów, aby regulować obroty.
Można mapować i nawigować bez odometrii (opcja w `navigation.yaml`), ale nie bez enkoderów.
Przesyłanie danych z IMU jest możliwe, ale nie jest proste: łącze WiFi/UDP gubi część pakietów IMU
wysyłanych z dużą częstotliwością.

## B.4 Arduino IDE: kompilacja i wgrywanie

### Kompilacja kończy się błędem „This code runs on ESP32”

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

Wybierz swoją płytkę w **Tools → Board → ESP32 Arduino** (zwykle ESP32 Dev Module). Jeśli ESP32
Arduino nie ma na liście, dodaj pakiet płytek Espressif ESP32 (rozdziały 2 i 8).

### Której wersji pakietu płytek ESP32 użyć?

Użyj **2.0.17**.

- Nie 2.0.15: HardwareSerial w tej wersji nie działa, więc LiDAR nie zwraca danych. Użyj 2.0.16
  lub nowszej.
- Nie 3.x: usunięto w niej `ledcAttachPin` i `ledcSetup`, więc firmware się nie skompiluje.

### „use of deleted function MotorController()” lub „ledcAttachPin was not declared”

Library Manager w Arduino IDE 2.x potrafi po cichu zastąpić biblioteki MotorController i PID
z firmware'u bibliotekami o tych samych nazwach. Skopiuj biblioteki z firmware'u z powrotem do
folderu bibliotek Arduino i zmień ich nazwy (na przykład na `MotorController_kaia`).

Wierszy `#include` w szkicu nie trzeba zmieniać: Arduino znajduje biblioteki po ich plikach
nagłówkowych, a nie po nazwach folderów. Możesz też zainstalować Arduino IDE od nowa i nie
instalować żadnych bibliotek innych producentów; używaj tylko tych dołączonych do firmware'u.

### Wgrywanie kończy się błędem „Failed to connect to ESP32: No serial data received”

Wgrywanie zatrzymuje się na `Connecting......`:

```
esptool.py v4.5.3
Serial port COM3
Connecting......................................

A fatal error occurred: Failed to connect to ESP32: No serial data received.
```

Spróbuj ponownie i gdy tylko pojawi się `Connecting...`, przytrzymaj przycisk **BOOT** na ESP32
przez 3–5 sekund, a potem go puść. To samo dotyczy wgrywania danych szkicu (SPIFFS). Niektóre
płytki w ogóle nie potrzebują BOOT.

### Wgrywanie w Ubuntu kończy się błędem „No module named 'serial'”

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

Zainstaluj pyserial (rozdział 8):

```
sudo apt install -y python3-pip
pip3 install pyserial
```

### Arduino IDE nie wykrywa portu COM ESP32

- Upewnij się, że ESP32 jest zasilany, a jego dioda zasilania świeci.
- Spróbuj innego kabla USB. Niektóre służą **tylko do ładowania** i nie mają przewodów danych.
- Układ USB-serial w ESP32 może być uszkodzony. Sprawdź ESP32 na innym komputerze, a inny ESP32 na
  swoim.

### Wgrywanie SPIFFS kończy się błędem „No port specified” lub „Could not open COM3”

```
SPIFFS Filesystem Uploader

Using partition: default
ERROR: No port specified, check IDE menus
```

Uruchom ponownie Arduino IDE i spróbuj jeszcze raz.

```
Uploading SPIFFS filesystem
C:\Users\ilya\AppData\Local\Arduino15\packages\esp32\tools\esptool_py\4.5.1/esptool.exe --chip esp32 --port COM3 --baud 921600 --before default_reset --after hard_reset write_flash -z --flash_mode dio --flash_freq 80m --flash_size detect 2686976 C:\Users\ilya\AppData\Local\Temp\tmp-16336-VVuaXOVTskId-.spiffs.bin
esptool.py v4.5.1
Serial port COM3

A fatal error occurred: Could not open COM3, the port doesn't exist
ERROR: Upload failed, error code: 2
```

- **Zamknij Serial Monitor**, to najczęstsza przyczyna; trzyma port zajęty.
- Upewnij się, że ESP32 jest podłączony, a jego port szeregowy USB działa.
- Spróbuj innego komputera albo innego ESP32.

### Wgrywanie SPIFFS kończy się błędem „SPIFFS_write error(-10010)”

```
SPIFFS_write error(-10010): unknown
error adding file!
```

Nazwa pliku w folderze `data` szkicu jest za długa. Nazwy plików mogą mieć najwyżej 30 znaków.

### Wgrywanie SPIFFS kończy się błędem „This chip is ESP32-S3 not ESP32”

```
A fatal error occurred: This chip is ESP32-S3 not ESP32. Wrong --chip argument?
SPIFFS Upload failed!
```

Wybierz właściwą płytkę w Arduino IDE.

### W Arduino IDE 2.x nie ma polecenia wgrywania SPIFFS

Arduino IDE 2.x potrzebuje osobnej wtyczki do wgrywania SPIFFS (rozdział 2): skopiuj całą
zawartość folderu `.arduinoIDE` wtyczki do `C:\Users\<your user name>\.arduinoIDE\plugins\`
i uruchom ponownie IDE. Jeśli polecenie nadal się nie pojawia, zainstaluj obok wersji 2.x Arduino
IDE 1.8.19 z jego wtyczką SPIFFS ([forum #87](https://github.com/makerspet/support/discussions/87)).

### Wgrywanie SPIFFS w Ubuntu kończy się błędem bez podania przyczyny

Wtyczka buduje obraz, nie wygląda na to, by próbowała go wgrać, i zgłasza błąd:

```
[SPIFFS] upload : /tmp/arduino_build_928471/kaiaai-esp32.spiffs.bin
[SPIFFS] address: 2686976
[SPIFFS] port   : /dev/ttyUSB0
[SPIFFS] speed  : 921600
[SPIFFS] mode   : dio
[SPIFFS] freq   : 80m

SPIFFS Upload failed!
```

Wgraj dane szkicu z komputera z Windows. Jedna z osób, które zbudowały robota, miała ten błąd za
każdym razem z Arduino IDE 1.8.19 w Ubuntu 24.04; Arduino IDE 2.x w Windows zadziałało
([forum #70](https://github.com/makerspet/support/discussions/70)).

### Serial Monitor wyświetla śmieci

- Ustaw w Serial Monitor prędkość 115200 baud.
- Naciśnij przycisk EN (reset) na ESP32. Śmieci często pojawiają się zaraz po wgraniu firmware'u.

### Które płytki ESP32 są obsługiwane?

ESP32, ESP32-S3 i ESP32-E. Każda ma odpowiadający jej plik konfiguracyjny w
[folderze data](https://github.com/kaiaai/firmware/tree/iron/kaiaai-esp32/data) firmware'u. Płytka
z zestawu używa domyślnego pliku
[`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

!!! warning
    Konfiguracja dla ESP32-S3 na zwykłym ESP32 (lub odwrotnie) może sprawić, że płytka przy każdym
    starcie wchodzi w tryb konfiguracji WiFi (tryb AP): konfiguracje używają innego pinu GPIO dla
    przycisku resetu, więc przycisk wygląda na stale wciśnięty.

## B.5 WiFi i łączenie z komputerem z ROS 2

### Co mówi dioda aktywności ESP32

| Dioda | Znaczenie |
|---|---|
| Świeci światłem ciągłym | Tryb AP: ESP32 uruchamia własny hotspot WiFi `KAIA.AI` do konfiguracji |
| Miga wolno, raz na sekundę | Łączenie z twoją siecią WiFi |
| Miga bardzo wolno, raz na 20 sekund | Połączono z WiFi, trwa łączenie z komputerem z ROS 2 |
| Miga szybko | Połączono z komputerem z ROS 2 |

### Jak zresetować konfigurację WiFi

Aby ponownie wpisać nazwę i hasło sieci WiFi lub adres IP komputera:

1. Włącz zasilanie ESP32 (przez USB lub z baterii).
2. Naciśnij przycisk resetu (EN) na ESP32.
3. W ciągu sekundy naciśnij i przytrzymaj BOOT. Dioda miga bardzo szybko.
4. Trzymaj BOOT, aż dioda zacznie świecić światłem ciągłym.
5. Puść BOOT. ESP32 uruchamia się ponownie w trybie AP (konfiguracji WiFi).
6. Połącz telefon lub komputer z siecią WiFi `KAIA.AI`, otwórz `http://192.168.4.1`, wpisz
   ustawienia i kliknij **Connect**. Connect zapisuje ustawienia i uruchamia ESP32 ponownie;
   przycisku Save nie ma.

!!! tip
    Po połączeniu z `KAIA.AI` możesz sprawdzić, co ESP32 zapisał, pod adresami
    `http://192.168.4.1/network.yaml` (ustawienia WiFi) i `http://192.168.4.1/config.yaml`
    (konfiguracja płytki) ([forum #93](https://github.com/makerspet/support/discussions/93)).

### ESP32 nie łączy się z WiFi

- Sprawdź wpisaną nazwę i hasło sieci WiFi.
- Twoja sieć WiFi musi działać w paśmie **2.4 GHz**; ESP32 nie obsługuje 5 GHz.
- Naciśnij przycisk resetu (EN) na ESP32. Często pomaga, jeśli WiFi jest poprawnie skonfigurowane.
- Upewnij się, że wgrano właściwy `config.yaml` dla twojej płytki (zob. następny punkt).
- Zresetuj konfigurację WiFi (powyżej) i wpisz ustawienia ponownie.

### ESP32 zawsze uruchamia konfigurację WiFi: „BOOT button pressed”

ESP32 nigdy nie dołącza do twojej sieci WiFi. Zamiast tego przy każdym starcie Serial Monitor
pokazuje przycisk BOOT jako wciśnięty, a ESP32 uruchamia hotspot konfiguracyjny `KAIA.AI`, choć
nie dotykasz przycisku:

```
/network.yaml found; loaded OK
/config.yaml found; loaded OK
To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
BOOT button pressed. Keep pressing for web config.
Setting up WiFi KAIA.AI; browse to http://192.168.4.1
```

Przycisk BOOT jest prawie na pewno sprawny. Dane szkicu zawierają niewłaściwy `config.yaml` dla
twojej płytki. Płytki obsługiwane przez firmware używają różnych pinów GPIO dla przycisku BOOT.
Konfiguracja napisana dla innej płytki wskazuje pin, którego twoja płytka nie używa, a firmware
odczytuje ten pin jako wciśnięty przycisk.

Aby to naprawić, wgraj jako dane szkicu konfigurację pasującą do twojej płytki (rozdział 3). Dla
płytki sterującej Maker's Pet BDC-30P z zestawu z 30-pinowym modułem Maker's Pet ESP32-E jest to
domyślny [`config.yaml`](https://github.com/kaiaai/firmware/blob/iron/kaiaai-esp32/data/config.yaml).

### ESP32 łączy się z WiFi, ale nie z komputerem z ROS 2

Serial Monitor ciągle wypisuje `Connecting to Micro-ROS agent ...` bez `success`.

- Upewnij się, że kontener `kaiaai/kaiaai:iron` działa i że wewnątrz niego uruchomiono
  `ros2 launch kaiaai_bringup physical.launch.py`.
- Upewnij się, że robot i komputer są w tej samej lokalnej sieci WiFi.
- Sieci WiFi w kawiarniach, restauracjach i na uczelniach często blokują komunikację między
  urządzeniami („izolacja klientów”). Przetestuj z hotspotem w telefonie
  ([forum #69](https://github.com/makerspet/support/discussions/69)).
- Upewnij się, że zapora sieciowa komputera przyjmuje przychodzące połączenia lokalne.
- Spróbuj wyłączyć program antywirusowy. (Avast zaczął blokować te porty w grudniu 2025).
- Sprawdź, czy adres IP komputera się nie zmienił. Jeśli tak, zresetuj konfigurację WiFi i wpisz
  nowy adres.

- W ostateczności przypisz publikowane porty do adresu IPv4 komputera w poleceniu `docker run`.
  To pomogło użytkownikowi Windows, który mógł pingować robota
  ([forum #93](https://github.com/makerspet/support/discussions/93)):

        docker run ... -p <PC IPv4 address>:8888:8888/udp -p <PC IPv4 address>:4430:4430/tcp ...

### Częste błędy CRC lub „message(s) lost”

Częste wiersze `RESULT_CRC_ERROR` i `N message(s) lost` w wyjściu ROS 2 (oraz zacięcia „queue
full” w RViz) prawie zawsze oznaczają zgubione pakiety WiFi, a nie usterkę LiDAR-u.

- Trzymaj robota i komputer blisko routera WiFi.
- Używaj osobnej sieci 2.4 GHz i unikaj intensywnego korzystania z WiFi podczas pracy robota:
  streamingu wideo, dużych pobrań, synchronizacji z chmurą (na przykład OneDrive).
- Sprawdź, czy komputerowi nie brakuje mocy procesora ani pamięci i czy bateria nie jest
  rozładowana.
- Zostaw kilka centymetrów wolnego miejsca wokół anteny PCB ESP32, z dala od miedzi i innych
  płytek, nad i pod nią, z końcem z anteną/USB skierowanym na zewnątrz. Nie umieszczaj ESP32 między
  LiDAR-em a płytką główną. Wybieraj moduł, którego antena wystaje poza krawędź płytki.
- Jeśli problem występuje tylko w jednym robocie, wypróbuj ESP32, o którym wiesz, że działa.
  Niektóre moduły słabo nadają
  ([forum #47](https://github.com/makerspet/support/discussions/47)).

### Błędy micro-ROS w Serial Monitor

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

Naciśnij przycisk resetu (EN) na ESP32.

## B.6 Docker i ROS 2 na komputerze

### `docker run` lub `docker pull` kończy się błędem „error during connect”

```
docker: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Silnik Dockera nie działa. Uruchom Docker Desktop i spróbuj ponownie.

### `docker run` kończy się błędem „Ports are not available”

```
docker: Error response from daemon: Ports are not available: exposing port TCP 0.0.0.0:4430 -> 0.0.0.0:0: listen tcp 0.0.0.0:4430: bind: An attempt was made to access a socket in a way forbidden by its access permissions.
```

Uruchom ponownie komputer z Windows.

### `docker run` kończy się błędem: nazwa kontenera „/makerspet” jest już używana

```
docker: Error response from daemon: Conflict. The container name "/makerspet" is already in use by container "e86601354246...". You have to remove (or rename) that container to be able to reuse that name.
```

Kontener `makerspet` z poprzedniej sesji nadal działa. Zatrzymaj go i ponownie uruchom
`docker run`:

```
docker container stop makerspet
```

Aby tego uniknąć, po zakończeniu pracy wyjdź ze wszystkich powłok kontenera, zamiast po prostu
zamykać okno PowerShell.

### RViz lub inny program z interfejsem graficznym nie startuje: „could not connect to display”

```
[rviz2-1] qt.qpa.xcb: could not connect to display host.docker.internal:0.0
[rviz2-1] qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
...
[ERROR] [rviz2-1]: process has died [pid 76, exit code -6, ...]
```

W Windows uruchom serwer X przed uruchomieniem jakiegokolwiek programu graficznego. W Ubuntu
sprawdź, czy użyto polecenia `docker run` dla Ubuntu (rozdział 8), a nie tego dla Windows.

### Nie mogę uruchomić X11: wyświetlaj programy graficzne przez VNC

Użyj VNC (na przykład zamiast XQuartz na Macu); TigerVNC i Xfce są w obrazie. Uruchom kontener
i serwer VNC, a potem połącz przeglądarkę VNC z `localhost:5901`:

```
docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -p 5901:5901 -e DISPLAY=:1 kaiaai/kaiaai:iron
# then, inside the container:
vncserver :1 -geometry 1920x1080 -depth 24 -localhost no
```

### Polecenie ROS 2 nie kończy się nawet po Ctrl-C

Z innego okna Bash w kontenerze wyświetl procesy poleceniem `ps -al` i zakończ (`kill`) zawieszone
procesy `ros2` i `python3` według PID (tutaj 334 i 272):

```
root@8ec422cb4258:/ros_ws# ps -al
F S   UID   PID  PPID  C PRI  NI ADDR SZ WCHAN  TTY          TIME CMD
4 S     0   272     1  0  80   0 - 107559 -     pts/0    00:00:00 ros2
4 S     0   334     1  0  80   0 - 210129 x64_sy pts/2   00:00:01 python3
4 R     0   713    66  0  80   0 -  1871 -      pts/1    00:00:00 ps
root@8ec422cb4258:/ros_ws# kill 334
root@8ec422cb4258:/ros_ws# kill 272
```

### Instalacja WSL2 w Windows się nie udaje

Postępuj według [instrukcji instalacji WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
i [strony rozwiązywania problemów z WSL](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
Microsoftu. W ostateczności uruchom Ubuntu w maszynie wirtualnej (dodatek A); ROS 2 będzie działać
z opóźnieniami.

### Jak zachować zmiany po ponownym uruchomieniu kontenera?

Nowy kontener z obrazu traci zmiany wprowadzone w starym. Zapisz działający kontener jako obraz;
aby mieć kopię zapasową poza komputerem, wypchnij go do własnego repozytorium w Docker Hub:

```
docker container commit makerspet kaiaai/kaiaai:iron
# optional backup to your own Docker Hub repo:
docker tag kaiaai/kaiaai:iron <your-docker-hub-user>/kaiaai:iron
docker push <your-docker-hub-user>/kaiaai:iron
```

Dla obrazu z Jazzy użyj `kaiaai/kaiaai:jazzy`.

!!! warning
    Nie zapisuj ani nie publikuj obrazu zawierającego sekrety, takie jak dane logowania do WiFi.


### Kilka robotów z jednego komputera

Najprościej: jeden kontener Dockera na robota, każdy z własną nazwą `--name` i własnym portem UDP
hosta. W konfiguracji WiFi każdego robota wskaż jego port:

```
docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
```

Aby uzyskać prawdziwe przestrzenie nazw topików, edytuj pliki YAML w
`/ros_ws/src/makerspet_mini/config` (na przykład
[`telem.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/telem.yaml)), w stylu
Turtlebot3. W obrazie z Jazzy każdy kontener dostaje własną sieć, więc `--ipc=host` nie jest
potrzebne.

### Część ROS 2 na Raspberry Pi (ARM64)

Obraz Dockera jest tylko dla x86-64, więc na płytce ARM64, takiej jak Raspberry Pi, zainstaluj
ROS 2 bezpośrednio w systemie:

1. Zainstaluj Ubuntu 22.04 na Pi.
2. Zainstaluj ROS 2 Iron skryptem
   [`install_ros2_iron_ubuntu_22_04.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh)
   (albo według oficjalnej instrukcji ROS 2 Iron dla Ubuntu).
3. Zainstaluj dodatki Kaia.ai skryptem
   [`install_kaiaai_iron.sh`](https://github.com/kaiaai/install/blob/iron/ubuntu/install_kaiaai_iron.sh).

Dla ROS 2 Jazzy użyj Ubuntu 24.04 ze skryptami
[`install_ros2_jazzy_ubuntu_24_04.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh)
i [`install_kaiaai_jazzy.sh`](https://github.com/kaiaai/install/blob/jazzy/ubuntu/install_kaiaai_jazzy.sh).

!!! note
    Robot z zestawu nie ma na pokładzie Raspberry Pi; Pi zastępuje tylko komputer.

## B.7 LiDAR

Sprawdzaj po kolei: czy LiDAR się obraca, czy ESP32 odbiera jego dane, czy dane docierają do ROS 2.

### LiDAR się nie obraca

LiDAR powinien zacząć się obracać, gdy robot połączy się z komputerem z ROS 2. Jeśli tak się nie
dzieje:

- Sprawdź okablowanie LiDAR-u.
- Sprawdź, czy twój model jest na [liście obsługiwanych modeli LiDAR-ów](https://github.com/kaiaai/kaiaai).
- Upewnij się, że zarówno firmware, jak i ROS 2 są skonfigurowane dla twojego modelu (zob. niżej).
  Oba domyślnie zakładają LDROBOT LD14P.

### Sprawdź, czy ESP32 odbiera dane z LiDAR-u

Gdy LiDAR się obraca, obserwuj telemetrię w Serial Monitor. **LiDAR RPM nie może wynosić zero:**

```
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -61dBm
Telem avg 46 max 52ms, LiDAR RPM 4.75, wheels RPM 0.00 0.00, battery 8.00V, RSSI -62dBm
```

`LiDAR RPM 0.00` oznacza, że ESP32 nie dostaje danych z LiDAR-u. Sprawdź okablowanie i konfigurację
modelu.

```
Telem avg 50 max 51ms, LiDAR RPM 0.00, wheels RPM 0.00 0.00, battery 0.99V, RSSI -59dBm
```

!!! note
    Podobnie wyglądające modele nie muszą być zgodne. Osoba z LiDAR-em LDROBOT LD14 (nie LD14P)
    widziała `LiDAR RPM 0.00` i brak skanu w RViz; LD14P rozwiązał problem
    ([forum #62](https://github.com/makerspet/support/discussions/62)).

### Sprawdź, czy dane z LiDAR-u docierają do ROS 2

Uruchom RViz:

```
ros2 launch kaiaai_bringup monitor_robot.launch.py
```

Powinny być widoczne punkty LiDAR-u na żywo. Jeśli ich nie ma, przeczytaj wyjście w terminalu ROS 2:

- Sprawdź wypisany model LiDAR-u (`LDS model ...`). Jeśli to nie twój, strona ROS 2 jest źle
  skonfigurowana (zob. niżej).
- Poszukaj błędów CRC i wierszy „message(s) lost”. Powoduje je zawodne WiFi (B.5), ale także zły
  model LiDAR-u w konfiguracji ROS 2.

![Wypisany jest oczekiwany model LiDAR-u; „message(s) lost” oznacza zgubione pakiety WiFi. Z forum #25.](https://github.com/user-attachments/assets/c7fda637-d084-416d-a58a-f7c5d3da015b)

### LiDAR inny niż LD14P

Zmień model w **dwóch** miejscach:

1. **W firmware.** W sekcji `lidar:` pliku `config.yaml` zakomentuj wszystkie wiersze `model:`
   oprócz swojego, a potem ponownie wgraj dane szkicu. Przy starcie Serial Monitor powinien
   wypisać `LIDAR model` i twój model.
2. **W ROS 2.** W kontenerze ustaw `lidar_model` w `/ros_ws/src/makerspet_mini/config/telem.yaml`
   (na przykład `3IROBOTIX-DELTA-2G`). Zapisz kontener jako obraz, aby zachować zmianę (B.6).

([forum #25](https://github.com/makerspet/support/discussions/25)). Instrukcje podłączenia:

- [How to Connect YDLIDAR X3, X3PRO, X2, X2L, X4 and SCL to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-ydlidar-x3-to-makerspet-esp32-boards/)
- [How to Connect Delta-2A, 2B and 2G LiDAR to Maker's Pet ESP32 Boards](https://makerspet.com/blog/connect-delta-2g-lidar-to-makerspet-esp32-boards/)
- [How-to: Connect Xiaomi $15 LDS02RR LiDAR to ESP32, Arduino](https://makerspet.com/blog/how-to-connect-xiaomi-lds02rr-lidar-to-esp32/)

<div class="pair" markdown="1">
![Delta-2G podłączony do portu LiDAR-u na BDC-30P. Z forum #25.](https://github.com/user-attachments/assets/efa3c748-385b-4ef0-a5e1-f2a4f095ffc0)
![Rozkład pinów złącza LDS02RR. Z forum #45.](https://github.com/user-attachments/assets/ca33c694-9f5c-4e41-8da6-7238dcec8b82)
</div>

!!! tip
    Wyjście TX Delta-2G podaje 5 V, a nie 3.3 V. Możesz włączyć szeregowo z TX rezystor (od 100 Ω
    do 10 kΩ) ([forum #25](https://github.com/makerspet/support/discussions/25)).

### Tańszy adapter DIY do LDS02RR

Jeśli wysyłka oficjalnego adaptera LDS02RR jest za droga, steruj silnikiem LiDAR-u przez
TB6612FNG podłączony według [schematu LDS02RR-ADPT-V030](https://github.com/makerspet/store/blob/main/LDS02RR-ADPT-V030/schematic.pdf).
Położenie złącza widać na zdjęciach produktu (i na rozkładzie pinów powyżej, z
[forum #45](https://github.com/makerspet/support/discussions/45)), więc nie trzeba otwierać
obudowy. Pliki produkcyjne adaptera (CAM/CPL) nie są już udostępniane.

### Które piny ESP32 dla UART LiDAR-u? (ESP32-S3, WROVER)

- **ESP32-S3:** sprzętowy port szeregowy 1 na GPIO17 (TX) i GPIO18 (RX).
- **ESP32-WROVER:** GPIO16 i GPIO17 są zarezerwowane dla PSRAM. Przenieś TX/RX LiDAR-u na
  GPIO32/33.

Jeśli LiDAR wyłącza się, zanim osiągnie prędkość (błąd obrotów silnika), zwiększ
`scan_rpm_err_thresh`, aby dać mu czas na rozpędzenie się.

## B.8 Mapowanie i nawigacja

### Najpierw przygotuj pomieszczenie

- Zasłoń (na przykład kartonem) obiekty, których LiDAR nie wykrywa: czarne (nieodbijające)
  i przezroczyste obiekty, obiekty poniżej płaszczyzny lasera, bardzo cienkie obiekty, takie jak
  rzadka drobna siatka, lustra i obiekty silnie odbijające światło oraz obiekty oświetlone światłem
  bogatym w bliską podczerwień (słońce, żarówki).
- Robot nie przejedzie przez gruby dywan ani przez progi wyższe niż około 5 mm (1/5″).
- Podczas mapowania nie zmieniaj otoczenia; nie otwieraj ani nie zamykaj drzwi.
- Uprzątnij bałagan i zostaw dużo miejsca między przeszkodami.
- Zablokuj dostęp do pochylni. Pochyła podłoga przechyla płaszczyznę lasera LiDAR-u i psuje mapę.

### Błędy „Goal Failed”

Robot nie może znaleźć bezpiecznej trasy, zwykle dlatego, że przeszkody są zbyt blisko siebie.
Odrzuca trasę, która przechodzi za blisko przeszkody, nawet jeśli jej nie dotyka.

- Upewnij się, że masz czystą mapę.
- Usuń przeszkody, a między pozostałymi zostaw dużo miejsca.

![Czysta mapa.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Nawigacja może się też nie udawać na wolnym komputerze. Błędy takie jak
`Transform data too old when converting from odom to map` oznaczają, że przetwarzanie odometrii
trwało zbyt długo. Zamknij ciężkie programy albo użyj szybszego komputera.

Prędkość, promień strefy buforowej (inflation radius, czyli jak daleko robot trzyma się od
przeszkód) i inne ustawienia są w pliku `/ros_ws/src/makerspet_mini/config/navigation.yaml`
w kontenerze
([na GitHubie](https://github.com/makerspet/makerspet_mini/blob/iron/config/navigation.yaml)). Do
strojenia wyszukaj „ROS2 Nav2 tuning”; jeśli znajdziesz lepsze wartości, podziel się nimi na forum.

!!! note
    Jeśli zmieniono rozmiar robota (własna konstrukcja), zaktualizuj go w pliku `config.yaml`
    firmware'u, w URDF i ewentualnie w `navigation.yaml`
    ([forum #60](https://github.com/makerspet/support/discussions/60)).

### Mapa jest przekrzywiona lub zniekształcona

Mapuj powoli, zarówno jadąc prosto, jak i skręcając; przy szybkim ruchu SLAM mocno przekrzywia
mapę. Najpierw sprawdź czujniki poleceniem `ros2 launch kaiaai_bringup monitor_robot.launch.py`,
a potem mapuj, sterując robotem przez teleoperację. Zacznij od prostego pokoju (jedna przeszkoda
pośrodku).

Jeśli mapa zniekształca się właśnie wtedy, gdy robot się porusza, sprawdź też kalibrację enkoderów
(następny punkt).

### Mapa się zniekształca albo robot wyjeżdża poza mapę (kalibracja enkoderów)

Rzeczywista prędkość kół prawdopodobnie nie zgadza się z zadaną, zwykle dlatego, że PPR enkodera
(liczba impulsów na obrót) w `config.yaml` jest błędne.

1. Odczytaj bieżące wartości:

        ros2 param get /pet motor.encoder.ppr

    Przydatne są też: `motor.left.encoder.now`, `motor.right.encoder.now`, `motor.left.rpm.now`,
    `motor.right.rpm.now`, `base.wheel.diameter` i `base.wheel.track`.

2. Policz impulsy enkodera na jeden pełny obrót koła i podziel przez 4. Firmware mnoży
   skonfigurowane PPR przez 4 ze względu na zbocza kwadraturowe, więc wpisz wartość 1×.
3. Ustaw poprawne PPR i maksymalne obroty (Max RPM), które silnik naprawdę osiąga, a potem ponownie
   wgraj dane szkicu.


### Skan lub mapa przesuwa się w bok, gdy robot jedzie prosto

Jeśli skan lub mapa przesuwa się razem z robotem, gdy jedzie prosto, a skręty wyglądają dobrze
(i odometria jest skalibrowana), LiDAR jest zamontowany obrócony względem swojego układu
współrzędnych w URDF. Dodaj odpowiednie przesunięcie kąta odchylenia (yaw) do `rpy` złącza lasera;
dla LiDAR-u zamontowanego odwrotnie (o 180 stopni) dodaj 3.14 rad.

### Robot jedzie zbyt wolno podczas nawigacji

Prędkość nawigacji ustawia kontroler Nav2, a nie teleoperacja. W `navigation.yaml`, w sekcji
`controller_server`, pod `FollowPath`:

- `max_vel_x`: maksymalna prędkość do przodu w m/s (domyślnie 0.22), najważniejsza. Zwiększaj ją
  stopniowo, na przykład do 0.30, i ustaw `max_speed_xy` na tę samą wartość.
- `max_vel_theta`: maksymalna prędkość obrotu w rad/s (domyślnie 1.0).
- `acc_lim_x` i `acc_lim_theta`: opcjonalnie zwiększ je, aby robot szybciej osiągał zadaną
  prędkość.

[`config/teleop_keyboard.yaml`](https://github.com/makerspet/makerspet_mini/blob/iron/config/teleop_keyboard.yaml)
podaje limit napędu jako `max_lin_vel: 0.4` m/s i `max_ang_vel: 7.72` rad/s (dla silnika 200 RPM,
ograniczone do 90%), więc trzymaj `max_vel_x` wyraźnie poniżej 0.4. Przy większej prędkości
planer ma mniej czasu na reakcję, więc zwiększaj wartości małymi krokami i testuj.

Po edycji uruchom ponownie nawigację. Aby zachować zmianę, zapisz kontener jako obraz z tagiem
obrazu, którego używasz:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

### Robot stuka

Jeśli części były drukowane w 3D, ustaw w slicerze **Seam Position** na **Random** dla rolki
podporowej, inaczej szew może powodować stukanie. To samo zrób dla kół, inaczej robot może się
lekko kołysać (dodatek D).

## B.9 Wzorcowe wyjście Serial Monitor

### Prawidłowy start: połączenie z WiFi i z komputerem z ROS 2

Działający robot po resecie (bez wierszy z boot ROM):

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

Ten zapis pochodzi z zasilania przez USB przy wyłączonej baterii, stąd około 1 V i zerowe obroty
LiDAR-u. Z włączoną baterią spodziewaj się napięcia swojej baterii i niezerowego LiDAR RPM (B.7).

Miejsce, w którym start się zatrzymuje, mówi, gdzie szukać:

- Zatrzymuje się na `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`: tryb konfiguracji
  WiFi. Połącz się z `KAIA.AI` i skonfiguruj go (B.5).
- Powtarza `Connecting to WiFi ...`: zob. „ESP32 nie łączy się z WiFi” (B.5).
- Powtarza `Connecting to Micro-ROS agent ...`: zob. „ESP32 łączy się z WiFi, ale nie z komputerem
  z ROS 2” (B.5).

### Firmware wgrany, ale brak danych szkicu

ESP32-E z zestawu wypisuje:

```
Kaia.ai firmware version 0.8.0-iron
ESP IDF version v4.4.7-dirty
SPIFFS mounted successfully
Sketch data not found. Please upload sketch data.
```

Wgraj dane szkicu (rozdział 3).
