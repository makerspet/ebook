# 8. Użyj komputera z Ubuntu zamiast Windows

Wideo (po angielsku): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Ten rozdział powtarza rozdziały 2 i 3 na komputerze z **Ubuntu 22.04**. Różnice: dajesz swojemu
użytkownikowi dostęp do portów szeregowych, instalujesz dwa elementy Pythona potrzebne do wgrywania
na ESP32, używasz Docker Engine zamiast Docker Desktop i udostępniasz kontenerowi swój ekran X11
zamiast uruchamiać serwer X. Kroki takie same jak w Windows są opisane krótko i odsyłają do
rozdziału 3.

Zarezerwuj około godziny plus czas na pobranie obrazu Dockera. Potrzebujesz zmontowanego robota,
kabla USB do ESP32 i sieci WiFi 2.4 GHz.

![Instalacja oprogramowania i uruchomienie robota w Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Zainstaluj Arduino IDE 1.8.19

1. Na arduino.cc kliknij **Software**, przewiń do **Legacy IDE (1.8.X)** i pobierz **Arduino IDE
   1.8.19** w wersji **Linux 64 bits**. (**Just download** pomija darowiznę).

   ![Pobierz Legacy IDE 1.8.19 dla 64-bitowego Linuksa.](yt:fHPyjVdTNg4@0:38)

2. Otwórz terminal: kliknij siatkę **Apps**, wpisz `terminal`, kliknij ikonę Terminala prawym
   przyciskiem i wybierz **Add to Favorites**.
3. Rozpakuj archiwum (klawisz **Tab** uzupełnia nazwy plików):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Rozpakowywanie archiwum Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Uruchom skrypt instalacyjny. Poprosi o hasło, bo instaluje program dla całego systemu:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Skrypt instalacyjny kończy się komunikatem „done!”.](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. W **Apps** dodaj **Arduino IDE** do ulubionych i uruchom je.

## Dodaj toolchain ESP32

Tak samo jak w rozdziale 3.

1. W **File → Preferences** wklej ten adres w pole **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Dodawanie adresu płytek Espressif.](yt:fHPyjVdTNg4@1:58)

2. W **Tools → Board → Boards Manager** ustaw **Type** na **Contributed**, znajdź **esp32 by
   Espressif Systems**, wybierz **2.0.17** i kliknij **Install**.

   ![Zainstaluj esp32 w wersji 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Wybierz **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Wybierz ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Od czasu nagrania filmu"
    Zostań przy pakiecie płytek ESP32 w wersji **2.0.17**. W 2.0.15 HardwareSerial nie działa:
    firmware się kompiluje, ale LiDAR nie zwraca danych. Wersje 3.x usunęły
    `ledcAttachPin`/`ledcSetup`, których firmware potrzebuje.

## Daj sobie dostęp do portów szeregowych i zainstaluj pyserial

W Ubuntu porty szeregowe mogą otwierać tylko członkowie grupy `dialout`, a program do wgrywania na
ESP32 (`esptool.py`) wymaga dwóch poprawek w Pythonie.

1. Dodaj swojego użytkownika do grupy `dialout` (w filmie `YOUR_USERNAME` to `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Uruchom komputer ponownie**, aby członkostwo w grupie zaczęło działać.

3. Zainstaluj pip i bibliotekę Pythona do obsługi portu szeregowego:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial zainstalowany.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Zignoruj ostrzeżenie, że `pyserial-miniterm` i `pyserial-ports` nie są w PATH; Arduino IDE ich
   nie używa.

!!! tip "Wgrywanie kończy się błędem „No module named 'serial'”"
    Bez pyserial wgrywanie kończy się komunikatem `ModuleNotFoundError: No module named 'serial'`
    i `Error compiling for board ESP32 Dev Module.` Uruchom dwa powyższe polecenia i wgraj ponownie.

## Pobierz firmware i skopiuj go do sketchbooka

1. Na [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) kliknij **Releases**, rozwiń
   **Assets** pod najnowszym wydaniem i pobierz **Source code (tar.gz)**.

   ![Pobierz najnowsze wydanie firmware'u.](yt:fHPyjVdTNg4@3:21)

2. Rozpakuj je i skopiuj zawartość do swojego sketchbooka, `~/Arduino`. W filmie użyto wydania
   0.8.4; użyj numeru wersji ze swojego pliku:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` powinno pokazać `kaiaai-esp32` (szkic), `libraries`, `LICENSE`, `README.md` i `tools`.
   W `tools` jest wtyczka **ESP32FS** do **ESP32 Sketch Data Upload**, więc inaczej niż w Windows
   nie instalujesz osobnej wtyczki SPIFFS.

3. Narzędzia do wgrywania na ESP32 wywołują `python`, a Ubuntu 22.04 ma tylko `python3`. Utwórz
   dowiązanie:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware skopiowany, dowiązanie do pythona utworzone.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` oznacza, że dowiązanie już
    istnieje (na przykład z pakietu `python-is-python3`); pomiń ten krok.

## Wgraj firmware

1. Uruchom ponownie Arduino IDE, aby wczytało nowe biblioteki i ESP32FS.
2. Otwórz `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Zanim** podłączysz robota, zanotuj porty w **Tools → Port**. Na moim komputerze jest tylko
   `/dev/ttyS0`, wbudowany port szeregowy.

   ![Przed podłączeniem na liście jest tylko /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Podłącz ESP32, gdy włącznik zasilania robota jest w pozycji **OFF**.
5. W **Tools → Port** wybierz nowy port, zwykle `/dev/ttyUSB0`.

   ![Wybierz /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        Możesz też uruchomić `ls /dev/ttyUSB*` przed podłączeniem i po nim; nowy wpis to twój robot.

6. Kliknij **Upload**. Gdy w oknie wyjścia pojawi się `Connecting....`, przytrzymaj **BOOT** przez
   3–5 sekund.

   ![Przytrzymaj BOOT przez 3–5 sekund, gdy IDE się łączy.](yt:fHPyjVdTNg4@4:50)

## Wgraj dane konfiguracyjne

Folder `data` szkicu zawiera pliki YAML opisujące piny ESP32 na płytce i parametry robota (średnicę
podstawy i kół, rozstaw kół, typ silnika, liczbę impulsów enkodera i inne).

1. Naciśnij **Ctrl+K** (**Sketch → Show Sketch Folder**) i otwórz folder `data`.
2. Zostaw plik YAML dla swojej płytki i robota, a pozostałe pliki `config*.yaml` usuń. Dla
   BLD-120MM-PACK (korpus Mini, płytka BDC-30P) zostaw `config_mini_bdc_30p.yaml`.

   ![Zostaw config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Zmień jego nazwę na `config.yaml`.

   ![Zmień nazwę na config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Odłącz ESP32 i podłącz go ponownie.
5. Wybierz **Tools → ESP32 Sketch Data Upload** i przytrzymaj **BOOT** przez 3–5 sekund, gdy
   nawiązuje połączenie.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Po zakończeniu odłącz i ponownie podłącz ESP32.

!!! update "Wgrywanie SPIFFS w Ubuntu się nie udaje"
    Wtyczka SPIFFS w Ubuntu czasem buduje obraz (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`),
    a potem wypisuje `SPIFFS Upload failed!`, nawet nie próbując go wgrać. Wtedy wgraj dane raz
    z komputera z Windows (rozdział 3), a potem dalej używaj Ubuntu.

## Skonfiguruj WiFi robota

1. Otwórz **Tools → Serial Monitor** (monitor portu szeregowego) z prędkością **115200** baud.
   Powinny pojawić się wersja firmware'u, `SPIFFS mounted successfully`,
   `/config.yaml found; loaded OK` i `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Skopiuj adres IP swojego komputera (zwróć uwagę na wielkie `I`):

    ```bash
    hostname -I
    ```

   ![Konfiguracja WiFi gotowa (u góry); adres IP komputera (u dołu).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Jeśli polecenie wypisze kilka adresów (jeden może należeć do Dockera), użyj adresu z sieci
        domowej, na przykład `192.168.1.x`.

3. Połącz komputer z siecią WiFi **KAIA.AI**.
4. Otwórz w przeglądarce `http://192.168.4.1`, wpisz nazwę swojej sieci 2.4 GHz w **SSID 2.4GHz**
   i hasło w **WiFi Password**, wklej adres IP komputera w **Local PC IPv4** i kliknij **Connect**.

   ![Strona Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Połącz komputer z powrotem z lokalną siecią WiFi.
6. W Serial Monitor robot wypisuje `Connecting to WiFi ...`; jeśli na tym utknie, naciśnij **EN**
   (reset). Po połączeniu wczytuje `/network.yaml`, wypisuje model płytki i LiDAR-u, po czym
   powtarza `Connecting to Micro-ROS agent 192.168.1.139 ...` z adresem IP twojego komputera. Tak
   ma być: ROS 2 jeszcze nie działa.

   ![Robot dołącza do twojej sieci WiFi.](yt:fHPyjVdTNg4@7:28)

## Zainstaluj Docker Engine

1. Otwórz stronę Dockera [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. W sekcji **Install using the apt repository** skopiuj krok 1 (*Set up Docker's apt repository*)
   i uruchom go w terminalu. Kopiuj go ze strony Dockera, bo jest aktualizowany.

   ![Skopiuj krok 1 ze strony Dockera.](yt:fHPyjVdTNg4@7:51)

3. Uruchom krok 2 (*Install the Docker packages*). W czasie nagrywania filmu wyglądał tak:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Instalacja pakietów Dockera.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Przetestuj instalację; powinien pojawić się komunikat **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker zainstalowany.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Każde polecenie `docker` w tym rozdziale zaczyna się od `sudo`. Aby się go pozbyć, zobacz
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/)
    w dokumentacji Dockera.

## Pobierz obraz oprogramowania robota

1. Miej otwartą stronę [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) w sekcji
   **Launch ROS2/Kaia.ai (Docker only)**; jej wiersze `# Ubuntu` to polecenia poniżej.
2. Pobierz obraz (kilka gigabajtów):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Pobieranie kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Zainstaluj Terminator

**Terminator** dzieli jedno okno na trzy lub cztery powłoki, których będziesz potrzebować.

1. Zainstaluj go:

    ```bash
    sudo apt install terminator
    ```

   ![Instalacja Terminatora.](yt:fHPyjVdTNg4@9:13)

2. Dodaj **Terminator** do ulubionych i uruchom go.
3. Naciśnij **Ctrl+Shift+O** (lub kliknij prawym przyciskiem i wybierz **Split Horizontally**),
   aby podzielić okno na dwa panele.

   ![Ctrl+Shift+O dzieli okno.](yt:fHPyjVdTNg4@9:37)

## Uruchom oprogramowanie robota

1. W **górnym** panelu uruchom kontener (wersja `docker run` z rozdziału 3 dla Ubuntu):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   W porównaniu z Windows:

   - `-v ~/maps:/root/maps` zapisuje mapy w `~/maps` zamiast w `c:\maps`.
   - `-p 8888:8888/udp` to port agenta micro-ROS robota; `-p 4430:4430/tcp` to ten sam dodatkowy
     port co w Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` oraz woluminy `/tmp/.X11-unix` i `${XAUTHORITY}`
     pozwalają RViz rysować na twoim pulpicie, więc serwer X nie jest potrzebny.

2. W **dolnym** panelu otwórz drugą powłokę w kontenerze:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Oba panele ze znakiem zachęty kontenera, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Uruchom robota

Od tego miejsca wszystko działa jak w rozdziale 3.

1. W górnym panelu rozpocznij uruchamianie robota:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Agent micro-ROS startuje na porcie 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Odłącz kabel USB, zamontuj LiDAR, jeśli go zdjęto, i włącz robota (**ON**).

3. Robot się łączy, górny panel wypisuje telemetrię, a LiDAR zaczyna się obracać.

   ![LiDAR obraca się, gdy robot się połączy.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Pojedyncze wiersze `1 message(s) lost` i `RESULT_CRC_ERROR` to zgubione pakiety WiFi i nie
        szkodzą. Jeśli przewijają się bez przerwy albo RViz się zacina, zobacz „Częste błędy CRC”
        w dodatku B.

4. W dolnym panelu uruchom teleoperację z klawiatury:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** jedzie do przodu, **x** do tyłu, **a** i **d** skręcają w lewo i w prawo, **spacja**
   zatrzymuje.

   ![Teleoperacja w dolnym panelu.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Zobacz robota na ekranie

1. Kliknij górny panel prawym przyciskiem, wybierz **Split Horizontally** i otwórz kolejną powłokę
   w kontenerze:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Uruchom wizualizację:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Trzy panele: uruchomienie, podgląd i teleoperacja.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz pokazuje skan LiDAR-u i czerwoną strzałkę kierunku. Steruj robotem z panelu teleoperacji
   i obserwuj, jak przesuwa się skan.

   ![RViz podczas jazdy z d, a i spacją.](yt:fHPyjVdTNg4@11:44)

## Wyłącz wszystko

1. Zamknij RViz.
2. Naciśnij **Ctrl+C** w każdym panelu.
3. Wpisz `exit` w górnym panelu. `--rm` usuwa kontener i zamyka pozostałe powłoki. Zamknij
   Terminator.

   ![Ctrl+C w każdym panelu, potem exit w górnym.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

Następnym razem wystarczy uruchomić kontener, uruchomić `physical.launch.py` i włączyć robota.
W kolejnych rozdziałach używaj polecenia `sudo docker run` z tego rozdziału wszędzie tam, gdzie
pokazane jest polecenie dla Windows.

!!! tip "Mapowanie w Ubuntu"
    Mapy zapisane w kontenerze w `/root/maps` trafiają do `~/maps` na twoim komputerze. Do symulacji
    pomiń `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Inne możliwości

**ROS 2 bez Dockera.** W Ubuntu 22.04 zainstaluj ROS 2 Iron i pakiety Kaia.ai dwoma skryptami
z [github.com/kaiaai/install](https://github.com/kaiaai/install). Uruchom je jako zwykły użytkownik;
same poproszą o hasło, gdy będą potrzebować `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Wszędzie tam, gdzie ten rozdział uruchamia `sudo docker exec -it makerspet bash`, otwórz zamiast
tego zwykły terminal.

**ROS 2 Jazzy.** Obraz z Jazzy, `kaiaai/kaiaai:jazzy`, uruchamiasz w Linuksie skryptem
`start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Bez Dockera, w Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Obraz Jazzy: dodawaj --ipc=host zawsze, gdy używasz --net=host"
    Obraz Jazzy przesyła wiadomości ROS 2 przez pamięć współdzieloną, a `start_jazzy.sh` używa
    `--net=host`. We własnym `docker run` z `--net=host` dodaj `--ipc=host`. Bez tego węzły ROS 2
    poza kontenerem (na twoim komputerze lub w innym kontenerze z `--net=host`) widzą jego topiki,
    ale nie dostają żadnych wiadomości. Węzły wewnątrz kontenera i robot działają w obu przypadkach.

**Raspberry Pi i inne płytki ARM64.** Obraz Dockera jest tylko dla x86-64. Zainstaluj na Pi Ubuntu
22.04 i uruchom dwa powyższe skrypty dla Iron (albo postępuj według oficjalnej instrukcji instalacji
ROS 2 Iron z pakietów .deb dla Ubuntu). Dla Jazzy użyj Ubuntu 24.04 i dwóch skryptów dla Jazzy.

**Ubuntu w maszynie wirtualnej w systemie Windows.** Jeśli WSL2 nie działa, możesz przejść ten
rozdział w maszynie wirtualnej z Ubuntu 22.04. Nie polecam tego: z mojego doświadczenia maszyna
wirtualna sprawia, że ROS 2 działa z opóźnieniami. Możesz też wgrać firmware z Windows (rozdział 3)
i uruchamiać w maszynie wirtualnej tylko ROS 2.
