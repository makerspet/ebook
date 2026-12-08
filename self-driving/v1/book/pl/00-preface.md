# O tej książce

Ten przewodnik krok po kroku prowadzi cię od woreczka z częściami do własnego robota z LiDAR-em,
który mapuje twój dom i sam dojeżdża do dowolnego miejsca, które klikniesz na mapie. Zmontujesz go,
zmapujesz pomieszczenie, zaprogramujesz go i oddasz stery asystentowi AI. Książka podąża za moim
kursem wideo Maker's Pet, dodaje poprawki i wskazówki, które zebrałem od osób budujących robota już
po nagraniu filmów, i zbiera wszystko w jednym miejscu, do czytania przy stole warsztatowym.


## Co zbudujesz

Robot ma około 120 mm średnicy. Mikrokontroler ESP32, programowany w Arduino IDE, napędza dwa
silniki N20 z przekładnią i enkoderami oraz odczytuje obrotowy czujnik odległości LiDAR. Przez WiFi
ESP32 komunikuje się z ROS 2 (Robot Operating System), działającym na twoim komputerze. ROS 2
wykonuje najcięższą pracę: buduje mapy, ustala, gdzie jest robot, i planuje trasę omijającą
przeszkody.

Gotowy robot potrafi:

- **Zmapować pomieszczenie zupełnie samodzielnie** dzięki SLAM i eksploracji granic
- **Sam dojechać** do dowolnego miejsca wybranego na mapie, omijając po drodze przeszkody
- **Jeździć sterowany ręcznie** z klawiatury komputera
- **Pokazywać odczyty LiDAR-u** na żywo na ekranie
- **Działać w symulacji 3D**, mapując wirtualny świat i nawigując w nim
- **Wykonywać nowe programy** w Pythonie lub C++, które zmienią jego zachowanie albo przetworzą dane
  z czujników

![Gotowy robot nawiguje samodzielnie, obok mapa budowana na żywo.](frames/finished_robot_navigating_on_its_own.jpg)

## Czego potrzebujesz

- **Części robota.** Zestaw Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) zawiera wszystko, w tym płytkę sterującą BDC-30P, moduł deweloperski Maker's Pet ESP32-E i
  LiDAR LDROBOT LD14P. Jeśli masz drukarkę 3D, możesz samodzielnie wydrukować części z tworzywa; pliki do
  druku znajdziesz w dodatku D.
- **Sześć baterii alkalicznych AA.**
- **Komputer** z Windows 10/11 lub Ubuntu 22.04. Komputer jest „mózgiem” robota, więc im szybszy,
  tym płynniejsze mapowanie i nawigacja.
- **Sieć WiFi 2.4 GHz**, do której mogą dołączyć robot i komputer. ESP32 nie obsługuje 5 GHz.
- **Kabel USB do transmisji danych** dla ESP32. Niektóre kable służą tylko do zasilania i nie
  zadziałają.
- **Mały śrubokręt i ściągacz izolacji.**

Doświadczenie w robotyce nie jest potrzebne.

**Sprzęt jest opcjonalny.** Możesz się uczyć bez fizycznego robota. W rozdziale 6 symulowany robot
działa w świecie 3D na twoim komputerze: sterujesz nim, mapujesz pokój i wysyłasz go do celów.
Programy z rozdziału 7 też działają na symulowanym robocie. Wystarczy ci komputer.

**Ile to zajmuje.** Jeśli masz już za sobą podobny zestaw, licz około godziny na każdy etap:
instalację oprogramowania, montaż i uruchomienie. Na pierwszą budowę zarezerwuj cały dzień.

## Jak zbudowana jest ta książka

| Rozdział | Co robisz | Wideo |
|---|---|---|
| 1. Zmontuj robota | Składasz części mechaniczne i elektryczne | 5 min |
| 2. Zainstaluj oprogramowanie na komputerze z Windows | Instalujesz Arduino IDE, firmware, WSL2, Dockera i serwer X | 7 min |
| 3. Wgraj firmware i uruchom robota | Wgrywasz firmware do ESP32, łączysz go z WiFi i testujesz silniki oraz LiDAR | 9 min |
| 4. Zmapuj pomieszczenie, sterując robotem | Sterujesz robotem z klawiatury i tworzysz pierwszą mapę | 6 min |
| 5. Pozwól robotowi samodzielnie eksplorować i jeździć | Autonomiczna eksploracja i nawigacja do celów | 6 min |
| 6. Ćwicz w symulacji | To samo mapowanie i ta sama nawigacja w symulatorze 3D, bez sprzętu | 10 min |
| 7. Zaprogramuj swojego robota | Dwa programy w Pythonie (obróć się do najbliższego obiektu, podążaj za mną), potem stery przejmuje asystent AI | |
| 8. Użyj komputera z Ubuntu zamiast Windows | Rozdziały 2 i 3 w wersji dla Linuksa | 13 min |
| Dodatek A | Ubuntu w maszynie wirtualnej w systemie Windows | 6 min |
| Dodatek B | Rozwiązywanie problemów i FAQ | |
| Dodatek C | Ściąga: polecenia, kody diody i linki | |
| Dodatek D | Druk 3D części robota z tworzywa | |

<div class="keep" markdown="1">
Wybierz swoją ścieżkę:

- **Komputer z Windows:** rozdziały 1 → 2 → 3 → 4 → 5.
- **Komputer z Ubuntu:** rozdziały 1 → 8 → 4 → 5.
- **Nie masz jeszcze robota?** Zainstaluj oprogramowanie na komputerze (rozdział 2 lub 8, bez
  części o Arduino), a potem przejdź od razu do rozdziałów 6 i 7.
</div>

Każdy rozdział zaczyna się od linku do filmu. Ilustracje to klatki z tego filmu, więc jeśli jakiś
krok nie jest jasny z obrazka, możesz obejrzeć ten fragment filmu.

<div class="page-break"></div>

## Konwencje

Polecenia do wpisania wyglądają tak:

```
docker container stop makerspet
```

Polecenia zaczynające się od `docker` uruchamiasz w oknie Windows PowerShell (lub w terminalu
Ubuntu); polecenia zaczynające się od `ros2` uruchamiasz w linuksowej powłoce oprogramowania robota,
którą otworzysz według instrukcji z rozdziału 3.

!!! update "Od czasu nagrania filmu"
    Takie ramki oznaczają poprawki i uzupełnienia dodane po publikacji filmów.
    Jeśli książka i film się różnią, kieruj się książką.

!!! tip
    Wskazówki ułatwiają wykonanie kroku albo chronią przed typowym błędem.

!!! warning
    Ostrzeżenia chronią twojego robota, baterie i komputer. Nie pomijaj ich.

## Wersje oprogramowania

To wydanie powstało dla firmware'u Kaia.ai 0.8.0 (ROS 2 Iron), pakietu płytek ESP32 dla Arduino
w wersji 2.0.17 i obrazu Dockera `kaiaai/kaiaai:iron`. Dostępny jest też obraz z ROS 2 Jazzy,
`kaiaai/kaiaai:jazzy`; zob. rozdział 8.

<div class="page-break"></div>

## Open source i gdzie szukać pomocy

Cały projekt jest open source. Oprogramowanie robota jest udostępnione na licencji Apache 2.0, więc
śmiało rób forki i modyfikuj je; proszę tylko o zachowanie informacji o autorach.

Jeśli utkniesz, najpierw zajrzyj do dodatku B. Jeśli nie opisuje twojego problemu, zapytaj na forum wsparcia
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) lub na
[serwerze Discord Maker's Pet](https://discord.gg/3y2JKz5T25). Aktualne uwagi do montażu zawsze znajdziesz na
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Powodzenia przy budowie!
