# 3. Wgraj firmware i uruchom robota

Wideo (po angielsku): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Wgrasz do ESP32 firmware i jego konfigurację („dane szkicu”), połączysz robota z siecią WiFi
i uruchomisz oprogramowanie ROS2 na komputerze. Na koniec będziesz sterować kołami z klawiatury
i zobaczysz dane z LiDAR-u na żywo.

Potrzebujesz zmontowanego robota (rozdział 1) i oprogramowania na komputerze z rozdziału 2. Zarezerwuj
około 30 minut.

## Wgraj firmware

Te kroki dotyczą Arduino IDE 2.x. Jeśli używasz IDE 1.8.19, zob.
[Jeśli używasz Arduino IDE 1.8.19](#ide1-upload) poniżej; różnią się tylko menu.

1. Otwórz szkic `kaiaai-esp32`. Jeśli IDE proponuje aktualizacje bibliotek lub płytek, kliknij **LATER**.

   ![Zamknij okienka z aktualizacjami. Nie aktualizuj.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Podłącz ESP32 do komputera przez USB, z włącznikiem zasilania na płytce w pozycji **off**.

   ![Podłącz kabel USB do ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. W wyborze płytki wybierz **DOIT ESP32 DEVKIT V1** i swój port COM (na filmie `COM3`).

   ![Wybierz płytkę i port COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Kliknij **Upload** (strzałka w prawo). Pierwsza kompilacja chwilę trwa.
5. Gdy w oknie wyjścia pojawi się `Connecting....`, naciśnij i przytrzymaj **BOOT** przez 3 do 5
   sekund, aby przełączyć ESP32 w tryb pobierania.

   <div class="pair" markdown="1">
   ![Wgrywanie zaczyna się łączyć…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…teraz naciśnij BOOT na 3–5 sekund.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Od czasu nagrania filmu"
    Niektóre płytki ESP32 nie wymagają naciśnięcia BOOT; jeśli wgrywanie udaje się bez tego, to
    w porządku. Jeśli kończy się błędem `Failed to connect to ESP32: No serial data received`,
    spróbuj ponownie i naciśnij BOOT, gdy tylko pojawi się `Connecting...`.

6. Sprawdź, czy wgrywanie się udało: wyjście kończy się na `Hash of data verified.`
   i `Hard resetting via RTS pin...`.

   ![Firmware wgrany pomyślnie.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Otwórz **Tools → Serial Monitor** (monitor portu szeregowego) z prędkością **115200 baud**
   i naciśnij przycisk **EN** (reset) na ESP32.

   ![Naciśnij przycisk resetu (EN) na ESP32.](frames/press_esp32_reset.jpg)

8. ESP32 się uruchamia i zgodnie z oczekiwaniami prosi o dane szkicu:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![ESP32 prosi o dane szkicu.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Wgraj dane szkicu

Dane szkicu to plik konfiguracyjny robota, `config.yaml`, oraz strona do konfiguracji WiFi. Leżą
w osobnym obszarze pamięci flash (SPIFFS), więc wgrywa się je osobno.

1. **Zamknij Serial Monitor**; blokuje on port COM i wgrywanie się nie uda.
2. Otwórz **Sketch → Show Sketch Folder** i wejdź do folderu `data`. Zawiera on `config.yaml`,
   który firmware wczytuje po włączeniu zasilania, pliki konfiguracyjne dla innego sprzętu,
   `favicon.png` i `index.html`.

   ![Folder data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Usuń wszystkie pliki `.yaml` **oprócz** `config_mini_bdc_30p.yaml`, czyli konfiguracji dla
   BLD-120MM-PACK z płytką BDC-30P. Zostaw `favicon.png` i `index.html`.
4. Zmień nazwę `config_mini_bdc_30p.yaml` na `config.yaml`. Ten plik ustawia piny ESP32, silniki i model LiDAR-u.

   <div class="pair" markdown="1">
   ![Zostaw tylko konfigurację BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…i zmień jej nazwę na config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Kliknij w oknie kodu, naciśnij **Ctrl+Shift+P**, wpisz `Upload` i kliknij
   **Upload SPIFFS to Pico/ESP8266/ESP32**. Przy `Connecting....` przytrzymaj **BOOT** przez 3 do 5 sekund.

   ![Wybierz Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Sprawdź, czy wgrywanie się udało: IDE pokazuje **SPIFFS upload completed!**

   ![Wgrywanie danych szkicu zakończone.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Jeśli od razu pojawi się błąd `ERROR: No port specified, check IDE menus.`, uruchom IDE ponownie
   i spróbuj jeszcze raz. To zdarza się często.

   ![Częsty błąd przy wgrywaniu SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Jeśli wgrywanie danych szkicu nadal się nie udaje"
    - `Could not open COM3, the port doesn't exist`: zamknij Serial Monitor, sprawdź kabel USB,
      spróbuj ponownie.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: nazwa któregoś pliku w `data`
      ma ponad 30 znaków.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: w IDE wybrano niewłaściwą płytkę.

    Więcej w dodatku B.

7. Zamknij kartę wyjścia SPIFFS Upload, ponownie otwórz Serial Monitor i naciśnij **EN**. ESP32
   wczytuje `config.yaml` i przechodzi w tryb konfiguracji WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Konfiguracja wczytana; gotowe do konfiguracji WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Jeśli używasz Arduino IDE 1.8.19 {: #ide1-upload }

Pomiń ten punkt, jeśli używasz IDE 2.x. W IDE 1.8.19 wykonaj te kroki zamiast dwóch powyższych
punktów.

### Wgraj firmware

1. Otwórz szkic `kaiaai-esp32`. Jeśli IDE proponuje aktualizacje bibliotek lub płytek, odrzuć je.
2. Podłącz ESP32 do komputera przez USB, z włącznikiem zasilania na płytce w pozycji **off**.

   ![Podłącz kabel USB do ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Wybierz **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Wybierz ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Wybierz swój port COM w **Tools → Port**.
5. Kliknij **Upload** (strzałka w prawo). Pierwsza kompilacja chwilę trwa.
6. Gdy w oknie wyjścia pojawi się `Connecting....`, naciśnij i przytrzymaj **BOOT** przez 3 do 5 sekund.

   ![Teraz naciśnij BOOT na 3–5 sekund.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Od czasu nagrania filmu"
    Niektóre płytki ESP32 nie wymagają naciśnięcia BOOT; jeśli wgrywanie udaje się bez tego, to
    w porządku. Jeśli kończy się błędem `Failed to connect to ESP32: No serial data received`,
    spróbuj ponownie i naciśnij BOOT, gdy tylko pojawi się `Connecting...`.

7. Poczekaj na koniec wgrywania i sprawdź, czy się udało: wyjście kończy się na
   `Hash of data verified.` i `Hard resetting via RTS pin...`.

   ![Wgrywanie firmware'u w IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Otwórz **Tools → Serial Monitor** i ustaw prędkość transmisji (baud rate) na **115200**.
9. Naciśnij przycisk **EN** (reset) na ESP32.

   ![Naciśnij przycisk resetu (EN) na ESP32.](frames/press_esp32_reset.jpg)

10. Sprawdź, czy ESP32 uruchamia nowy firmware i prosi o dane szkicu:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![ESP32 uruchamia nowy firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Wgraj dane szkicu

1. **Zamknij Serial Monitor.** Gdy jest otwarty, blokuje port COM i wgrywanie danych szkicu się
   nie udaje.
2. Otwórz **Sketch → Show Sketch Folder** i wejdź do folderu `data`.
3. Usuń wszystkie pliki `.yaml` **oprócz** `config_mini_bdc_30p.yaml`. Zostaw `favicon.png`
   i `index.html`.
4. Zmień nazwę `config_mini_bdc_30p.yaml` na `config.yaml`.

   ![Zmień nazwę na config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Uruchom **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Gdy w oknie wyjścia pojawi się `Connecting....`, naciśnij i przytrzymaj **BOOT** przez 3 do 5 sekund.

   <div class="pair" markdown="1">
   ![W oknie wyjścia pojawia się Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…teraz naciśnij BOOT na 3–5 sekund.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Sprawdź, czy wgrywanie się udało: pasek stanu pokazuje **SPIFFS Image Uploaded**, a wyjście
   kończy się na `Hash of data verified.` i `Hard resetting via RTS pin...`.

   ![Wgrywanie danych szkicu udane.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Jeśli wgrywanie danych szkicu się nie udaje"
    - `Could not open COM3, the port doesn't exist`: zamknij Serial Monitor, sprawdź kabel USB,
      spróbuj ponownie.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: nazwa któregoś pliku w `data`
      ma ponad 30 znaków.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: w IDE wybrano niewłaściwą płytkę.

    Więcej w dodatku B.

8. Ponownie otwórz **Tools → Serial Monitor**.
9. Naciśnij przycisk **EN** (reset) na ESP32.
10. Sprawdź, czy ESP32 wczytuje `config.yaml` i przechodzi w tryb konfiguracji WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![ESP32 się uruchamia i wczytuje config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Skonfiguruj WiFi robota

W trybie konfiguracji (tryb AP) ESP32 tworzy własny hotspot (punkt dostępu), `KAIA.AI`. Połącz się
z nim i na stronie internetowej podaj robotowi nazwę i hasło swojej sieci WiFi oraz adres IP
komputera, na którym działa oprogramowanie ROS2.

1. W trybie AP niebieska dioda aktywności (LED) na ESP32 **świeci światłem ciągłym**.

   ![Dioda aktywności świeci światłem ciągłym: tryb AP.](yt:tKfVU1n5TjA@4:04)

   | Dioda aktywności | Co robi robot |
   |---|---|
   | Świeci światłem ciągłym | Tryb AP, czeka na konfigurację WiFi |
   | Miga wolno, raz na sekundę | Łączy się z twoją siecią WiFi |
   | Miga bardzo wolno, raz na 20 sekund | Połączony z WiFi, łączy się z komputerem z ROS 2 |
   | Miga szybko | Połączony z komputerem z ROS 2 |

2. Na komputerze, w PowerShell lub `cmd.exe`, uruchom:

    ```
    ipconfig
    ```

3. Zanotuj **IPv4 Address** pod **Wireless LAN adapter Wi-Fi** (na filmie `192.168.1.113`), a nie
   adres karty VMware lub innej karty wirtualnej.

   ![Zanotuj IPv4 Address karty Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Połącz komputer z otwartą siecią **KAIA.AI**.

   ![Połącz się z KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Wejdź na `http://192.168.4.1`, aby otworzyć **Kaia.ai Robot Configurator**.

   ![Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Wpisz nazwę swojej sieci WiFi w polu **SSID 2.4GHz**, a jej hasło w polu **WiFi Password**.
7. Wpisz adres IPv4 komputera z kroku 3 w polu **Local PC IPv4** i kliknij **Connect**.

   ![Wpisz dane WiFi i IP komputera, potem kliknij Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Tylko WiFi 2.4 GHz"
    ESP32 nie obsługuje 5 GHz. Jeśli router ma osobne nazwy sieci, wpisz tę dla 2.4 GHz
    (na filmie `NETGEAR48`, a nie `NETGEAR48_5G`).

8. Strona pokazuje **Connecting to WiFi...** z zapisanymi ustawieniami (`dest_port 8888` to port,
   przez który robot łączy się z komputerem). Robot zapisuje je w `/network.yaml`, restartuje się
   i dołącza do twojej sieci WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Robot się zrestartował i dołączył do twojej sieci WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Zanim przejdziesz dalej, upewnij się, że komputer ponownie połączył się z twoją siecią WiFi.

!!! note "Jeśli zmieni się adres IP komputera"
    Na przykład po restarcie routera robot dołącza do WiFi, ale nie może znaleźć komputera.
    Zresetuj ustawienia WiFi robota (na końcu tego rozdziału) i wpisz nowy adres.

## Uruchom oprogramowanie robota na komputerze

1. Upewnij się, że Docker Desktop działa.

   ![Docker Desktop musi działać.](yt:tKfVU1n5TjA@5:30)

2. Upewnij się, że działa serwer X; wyświetla on okna oprogramowania robota (RViz) na pulpicie.
   Na filmie jest to VcXsrv uruchomiony przez XLaunch: ustaw **Display number** na `0`, a potem
   klikaj **Next** aż do **Finish**.

   ![W XLaunch ustaw Display number na 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Otwórz Windows PowerShell i uruchom kontener z oprogramowaniem robota:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Uruchom kontener kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Znak zachęty zmienia się na coś w rodzaju `root@6028bbee19de:/ros_ws#`: to linuksowa powłoka
   wewnątrz kontenera. Robot komunikuje się z komputerem przez port 8888/udp, stąd `dest_port 8888`.

!!! tip "Jeśli docker run się nie uda"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: uruchom Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: kontener z poprzedniej sesji
      nadal działa. Uruchom `docker container stop makerspet` i spróbuj ponownie. Następnym razem
      wychodź z każdej powłoki poleceniem `exit` zamiast zamykać okno.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: uruchom komputer ponownie.

## Uruchom robota i przetestuj silniki

1. Otwórz Serial Monitor w Arduino, aby śledzić komunikaty robota.
2. Postaw robota na podwyższeniu, na przykład na małym pudełku, tak aby koła obracały się swobodnie.

   ![Koła w powietrzu.](yt:tKfVU1n5TjA@6:10)

3. Ustaw włącznik zasilania w pozycji **on** i naciśnij **EN**. Robot dołącza do twojej sieci WiFi
   i próbuje połączyć się z komputerem (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Jeśli
   połączenie z WiFi się nie uda, naciśnij **EN** ponownie.
4. W powłoce kontenera uruchom:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Uruchom launch dla fizycznego robota.](yt:tKfVU1n5TjA@6:26)

5. Robot się łączy, a Serial Monitor co jakiś czas wypisuje stan:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Robot zgłasza swój stan w Serial Monitor.](frames/telem_robot_status.jpg)

6. Dioda aktywności miga teraz szybko.

!!! tip "Odczytaj wiersz stanu"
    `Telem` pokazuje prędkość LiDAR-u, prędkości kół, napięcie baterii i siłę sygnału WiFi (RSSI).
    **LiDAR RPM nie może wynosić zero.** Jeśli zostaje na `0.00`, sprawdź przewody LiDAR-u i czy
    `config.yaml` pasuje do twojego LiDAR-u (domyślnie LD14P).

!!! update "Od czasu nagrania filmu: antywirus"
    Oprogramowanie antywirusowe może blokować połączenie robota z komputerem. Mój Avast zaczął
    blokować te porty w grudniu 2025. Jeśli robot dołącza do WiFi, ale nigdy nie łączy się
    z komputerem, spróbuj wyłączyć antywirusa.

!!! tip "Połączony z WiFi, ale nie z komputerem?"
    Jeśli `Connecting to Micro-ROS agent ...` się powtarza i nie pojawia się `success`:

    - Sprawdź, czy w kontenerze działa `physical.launch.py`.
    - Sprawdź, czy robot i komputer są w tej samej sieci i czy sieć nie blokuje komunikacji między
      urządzeniami („izolacja klientów”), jak to często bywa w sieciach w kawiarniach, restauracjach i na uczelniach.
    - Sprawdź, czy adres IP komputera się nie zmienił.
    - Upewnij się, że komputer przyjmuje przychodzące połączenia lokalne, a antywirus ich nie
      blokuje (zob. ramka powyżej).

    Więcej w dodatku B.

7. W Windows Terminal naciśnij **Alt+Shift+-**, aby podzielić okno poziomo i otworzyć drugi panel
   PowerShell.
8. Kliknij w nim i otwórz kolejną powłokę w działającym kontenerze:

    ```
    docker exec -it makerspet bash
    ```

9. Uruchom aplikację do teleoperacji (zdalnego sterowania):

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Druga powłoka w kontenerze uruchamia teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Dla zaawansowanych: historia poleceń"
    W powłoce kontenera naciskaj strzałki **w górę** i **w dół**, aby przeglądać typowe polecenia
    robota. Zostały wczytane do historii basha podczas budowania obrazu Dockera.

10. Mając zaznaczony panel teleoperacji, steruj kołami:
    - Naciskaj **w** kilka razy, aby przyspieszyć do przodu do maksimum. Obserwuj, jak w Serial
      Monitor rosną obroty kół (RPM).
    - Naciśnij **x** kilka razy, aby zwolnić i jechać do tyłu.
    - Naciśnij **spację**, aby zatrzymać, potem **d**, aby obracać się w prawo.
    - Naciśnij **spację**, aby zatrzymać, potem **a**, aby obracać się w lewo.
    - Naciśnij **spację**, aby zatrzymać.

    ![Koła z maksymalną prędkością.](yt:tKfVU1n5TjA@7:12)

Jeśli oba koła obracają się we właściwą stronę, silniki działają. Jeśli koło się nie obraca,
obraca się w złą stronę albo kręci się tylko z pełną prędkością, zob. dodatek B.

## Sprawdź LiDAR

1. Wyłącz zasilanie i odłącz kabel USB.
2. Ponownie przykręć LiDAR do dystansów LiDAR-u **śrubami M3 z łbem półkulistym**.

   ![Ponownie przykręć LiDAR.](yt:tKfVU1n5TjA@7:48)

3. Kliknij w panelu PowerShell i naciśnij **Alt+Shift+-**, aby go podzielić. Jeśli panel otworzy
   się w złym miejscu, wpisz w nim `exit` i spróbuj ponownie.
4. Otwórz kolejną powłokę kontenera i uruchom wizualizację LiDAR-u:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Trzecia powłoka otwiera RViz.](yt:tKfVU1n5TjA@8:14)

   Otwiera się puste okno RViz.

5. Włącz robota. Białe punkty w RViz to to, co widzi LiDAR; czerwona strzałka pokazuje, w którą
   stronę zwrócony jest robot.

   ![Skan LiDAR-u na żywo w RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz się nie otwiera?"
    `could not connect to display host.docker.internal:0.0` oznacza, że serwer X nie działa.
    Uruchom go (display number 0) i ponów polecenie.

!!! note
    Pojedyncze wiersze `message(s) lost` i `RESULT_CRC_ERROR` są przy WiFi normalne. Aby pojawiały
    się rzadko, zapewnij robotowi silny sygnał WiFi i nie obciążaj sieci, gdy robot pracuje: na
    przykład nie oglądaj strumieniowo wideo na innym komputerze lub telefonie w tej samej sieci WiFi.

## Zamknij wszystko

1. Wyłącz robota.
2. Naciśnij **Ctrl+C** w każdej powłoce.
3. Wpisz `exit` w każdej powłoce. Wyjście z powłoki `docker run` zatrzymuje kontener, a `--rm`
   go usuwa, więc nazwa będzie wolna następnym razem.

Teraz zmapujesz pomieszczenie i sprawisz, że robot będzie jeździć samodzielnie, omijając przeszkody.

## Zresetuj ustawienia WiFi robota

Aby zmienić sieć WiFi lub adres IP komputera:

1. Włącz zasilanie ESP32 (przez USB lub z baterii).
2. Naciśnij **EN**, a potem w ciągu 1 sekundy naciśnij i przytrzymaj **BOOT**. Dioda miga bardzo szybko.
3. Trzymaj, aż dioda zacznie świecić światłem ciągłym.
4. Puść **BOOT**. ESP32 uruchamia się ponownie w trybie AP; skonfiguruj WiFi jeszcze raz, jak powyżej.

<div class="pair" markdown="1">
![Naciśnij EN, potem przytrzymaj BOOT.](yt:tKfVU1n5TjA@9:16)
![Puść BOOT: tryb konfiguracji WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Pełna dokumentacja i rozwiązywanie problemów:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) i dodatek B.
