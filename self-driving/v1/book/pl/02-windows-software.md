# 2. Zainstaluj oprogramowanie na komputerze z Windows

Wideo (po angielsku): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Ten rozdział ma dwie części. Najpierw zainstalujesz Arduino IDE z toolchainem ESP32 i firmware
robota, a potem sprawdzisz, czy firmware się kompiluje. Następnie zainstalujesz na komputerze
oprogramowanie, które steruje robotem: ROS2 działa na Linuksie, więc dodasz WSL2, Docker Desktop,
serwer X (do wyświetlania linuksowych programów z interfejsem graficznym) i PowerShell, a potem
pobierzesz obraz z oprogramowaniem robota.

Potrzebujesz komputera z Windows 10 (lub nowszym), co najmniej 8 GB RAM i dostępem do internetu,
ale nie robota. Licz się z dużymi plikami do pobrania i kilkoma restartami.

!!! note
    Na Ubuntu przejdź od razu do rozdziału 8. Jeśli chcesz tylko symulacji (rozdział 6), pomiń
    część o Arduino: zainstaluj WSL2, Docker Desktop, serwer X i PowerShell, a potem pobierz obraz
    Dockera.

!!! tip "Które Arduino IDE?"
    Działają zarówno Arduino IDE 2.x, jak i 1.8.19. Polecam **1.8.19**: jest sprawdzone i zamrożone,
    więc nic się w nim nie zmieni bez twojej wiedzy, a z 2.x miałem trochę kłopotów. Ten rozdział
    opisuje najpierw 2.x, potem [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Zainstaluj Arduino IDE 2

1. Na arduino.cc otwórz **Software** i w sekcji **Arduino IDE 2.x** pobierz pierwszą opcję dla
   **Windows** (Win 10 and newer, 64 bits). Na filmie użyto Arduino IDE 2.3.4.
   ![Opcje pobierania Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Uruchom instalator, zaakceptuj ustawienia domyślne i uruchom IDE. Jeśli Zapora Windows zapyta,
   kliknij **Allow**.

## Dodaj toolchain Espressif ESP32

Mózgiem robota jest ESP32, więc IDE potrzebuje kompilatora i SDK ESP32 od Espressif.

1. Otwórz **File → Preferences**. W polu **Additional boards manager URLs** wklej ten adres
   i kliknij **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: wklej adres Espressif i kliknij OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Otwórz **Tools → Board → Boards Manager**.
3. Wyszukaj `Espressif`. Przy **esp32 by Espressif Systems** wybierz wersję **2.0.17**, a nie
   najnowszą, i kliknij **INSTALL**. Potem zamknij IDE.
   ![Wybierz wersję 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Od czasu nagrania filmu"
    Zostań przy pakiecie płytek ESP32 w wersji **2.0.17**:

    - Nie **2.0.15**: ma uszkodzony HardwareSerial, więc firmware się kompiluje, ale LiDAR nie
      zwraca danych. Działa 2.0.16 lub nowsza; zalecana jest 2.0.17.
    - Nie **3.x**: usunięto w niej `ledcAttachPin`/`ledcSetup`, których używa firmware.

## Pobierz projekt firmware'u robota {: #download-the-robot-firmware-project }

1. Wejdź na [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) i kliknij
   **Releases**.
   ![Repozytorium kaiaai/firmware; Releases jest po prawej.](yt:IOQBNl0O_tI@1:34)
2. W najnowszym wydaniu rozwiń **Assets** i pobierz **Source code (zip)**.
   ![Pobierz Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Otwórz plik ZIP (w chwili pisania `firmware-0.8.6.zip`) i wejdź do jego folderu `firmware-*`.
   Zawiera on `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` i kilka plików.
   ![Zawartość folderu firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Skopiuj **całą** zawartość tego folderu do swojego folderu szkiców Arduino, zwykle
   `Documents\Arduino`. W ten sposób instalujesz projekt firmware'u i przetestowane wersje
   potrzebnych mu bibliotek.
   ![Skopiuj wszystko do folderu szkiców.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Twój folder szkiców jest pokazany jako **Sketchbook location** w **File → Preferences**. Jeśli
    używasz OneDrive, może się znajdować w OneDrive, jak na filmie.

## Zainstaluj wtyczkę Arduino IDE

Wtyczka `arduino-spiffs-upload` posłuży później do wgrania plików konfiguracyjnych robota do ESP32.

1. W pliku ZIP wejdź do `.arduinoIDE`, a potem do `plugins`.
2. Skopiuj całą zawartość do folderu wtyczek Arduino IDE, w razie potrzeby tworząc go:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Zastąp `YourUserName` swoją nazwą użytkownika Windows.

    ![Skopiuj arduino-spiffs-upload-1.1.5.vsix do folderu .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Skompiluj firmware

1. Uruchom Arduino IDE. Jeśli proponuje aktualizacje bibliotek lub płytek, kliknij **LATER**.
   Nowsze wersje mogą zepsuć kompilację.
   ![Kliknij LATER przy propozycjach aktualizacji.](yt:IOQBNl0O_tI@2:20)
2. Otwórz **File → Open** i otwórz szkic `kaiaai-esp32` z folderu szkiców.
3. Kliknij wybór płytki, wybierz **Select other board and port**, wyszukaj `doit`, zaznacz
   **DOIT ESP32 DEVKIT V1** i kliknij **OK**. Do kompilacji port nie jest potrzebny.
   ![Wybierz DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Kliknij **Verify** (ikona „ptaszka”). Kompilacja może potrwać kilka minut i powinna zakończyć się
   bez błędów, podsumowaniem zużycia pamięci.
   ![Firmware skompilowany.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Od czasu nagrania filmu"
    Library Manager w Arduino IDE 2.x potrafi bez ostrzeżenia zastąpić dołączone biblioteki
    `MotorController` i `PID` bibliotekami o tej samej nazwie od innych autorów, co powoduje błędy
    takie jak `use of deleted function MotorController()` lub `ledcAttachPin was not declared`.
    Zapobiegniesz temu, zmieniając nazwy bibliotek kaiaai w `Documents\Arduino\libraries` (na
    przykład na `MotorController_kaia`).

!!! tip "Błąd kompilacji: `#error This code runs on ESP32`"
    Nie wybrano płytki ESP32. Wybierz ją jak w kroku 3. Jeśli na liście nie ma płytek ESP32,
    najpierw dodaj toolchain Espressif.

## Jeśli wolisz Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Użyj tej wersji zamiast IDE 2; w przeciwnym razie przejdź do punktu
[Zainstaluj WSL2 w Windows](#install-windows-wsl2).

1. Na stronie **Software** w arduino.cc, w sekcji **Legacy IDE (1.8.X)**, pobierz **Arduino IDE
   1.8.19** dla Windows (Win 7 and newer). Zainstaluj je i uruchom.
   ![Arduino IDE 1.8.19 w sekcji Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. W **File → Preferences** wklej ten sam adres Espressif w polu **Additional Boards Manager
   URLs**. W **Tools → Board → Boards Manager** wyszukaj `esp32`, wybierz wersję **2.0.17**
   pakietu **esp32 by Espressif Systems** i kliknij **Install**.

<div class="pair" markdown="1">
![File → Preferences w IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Skopiuj projekt firmware'u do `Documents\Arduino` jak w punkcie
   [Pobierz projekt firmware'u robota](#download-the-robot-firmware-project). W IDE 1.8.19
   skopiowany folder `tools` dodaje polecenie **Tools → ESP32 Sketch Data Upload**; pomiń krok
   z wtyczką.
4. Otwórz **File → Open** i otwórz `Documents\Arduino\kaiaai-esp32`.
5. Otwórz **Tools → Board → ESP32 Arduino** i wybierz **ESP32 Dev Module**.
   ![Wybierz ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Kliknij **Verify**. Może to potrwać kilka minut i powinno zakończyć się bez błędów.
   ![Kompilacja w Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Zainstaluj WSL2 w Windows {: #install-windows-wsl2 }

ROS2, oprogramowanie sterujące robotem, działa na Linuksie. WSL2 (Windows Subsystem for Linux)
uruchamia Linuksa na twoim komputerze z Windows.

1. Kliknij **Start**, wpisz `cmd` i przy **Command Prompt** (Wiersz polecenia) wybierz **Run as
   administrator**.
   ![Uruchom wiersz polecenia jako administrator.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Uruchom to polecenie i poczekaj, aż zgłosi powodzenie:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 zainstalowany; uruchom komputer ponownie, aby zakończyć.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Uruchom komputer ponownie.

!!! update "Od czasu nagrania filmu"
    Jeśli instalacja WSL2 się nie powiedzie, postępuj zgodnie z instrukcjami Microsoftu dotyczącymi
    instalacji WSL i rozwiązywania problemów na learn.microsoft.com. W ostateczności uruchom Ubuntu
    w maszynie wirtualnej (dodatek A), choć z mojego doświadczenia ROS2 działa wtedy z opóźnieniami.

## Zainstaluj Docker Desktop

Docker za jednym razem instaluje i uruchamia duży zestaw oprogramowania do robotyki.

1. Wejdź na docs.docker.com/desktop/install/windows-install/ i pobierz
   **Docker Desktop for Windows - x86_64** (dla typowego komputera z procesorem Intel lub AMD).
   ![Pobierz instalator x86_64.](yt:IOQBNl0O_tI@4:54)
2. Uruchom `Docker Desktop Installer.exe`, zostaw zaznaczone **Add shortcut to desktop** i kliknij
   **OK**.
3. Po komunikacie **Installation succeeded** kliknij **Close and restart**.
   ![Kliknij Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop jest darmowy do użytku prywatnego; użycie komercyjne w większych firmach
    wymaga płatnej subskrypcji.

## Zainstaluj serwer X

Serwer X wyświetla na pulpicie Windows graficzny interfejs linuksowego oprogramowania robota, na
przykład widok mapy. Na filmie użyto VcXsrv.

1. Wejdź na [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) i kliknij
   **Download**.
   ![Pobierz VcXsrv z SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Uruchom instalator `vcxsrv` z domyślnymi składnikami i folderem.

## Uruchom Docker Desktop i serwer X

1. Uruchom **Docker Desktop** z ikony na pulpicie. Konto nie jest potrzebne: na ekranie logowania
   i w ankiecie kliknij **Skip**. Gdy Docker Engine wystartuje, zamknij okno; silnik działa dalej.

![Uruchamianie Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Uruchom **XLaunch** z pulpitu. Na ekranie **Display settings** ustaw **Display number** na `0`
   (zero), zostaw **Multiple windows** i kliknij **Next**. Zaakceptuj pozostałe ustawienia domyślne
   i kliknij **Finish**.
   ![Ustaw Display number na 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Uruchamiaj serwer X po każdym restarcie komputera, zanim włączysz jakikolwiek graficzny
    program robota. Jeśli RViz lub inny program graficzny ROS2 zgłasza `could not connect to display`,
    serwer X nie działa.

## Zainstaluj PowerShell

Polecenia Dockera dla robota będziesz wpisywać w PowerShell.

1. Wejdź na [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) i kliknij
   **Releases**.
   ![Otwórz wydania PowerShell.](yt:IOQBNl0O_tI@6:22)
2. W sekcji **Assets** najnowszego wydania pobierz `PowerShell-<version>-win-x64.exe` (na filmie
   `PowerShell-7.5.0-win-x64.exe`).
   ![Pobierz plik win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Uruchom instalator.
4. Kliknij **Start**, wpisz `powershell` i uruchom **PowerShell 7 (x64)**. Przypnij go do paska
   zadań.
   ![PowerShell 7 (x64), a nie starszy Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Pobierz obraz z oprogramowaniem robota

1. Upewnij się, że Docker Desktop działa.
2. W PowerShell wpisz:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull w PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Obraz jest duży. Po zakończeniu PowerShell wyświetli
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Obraz został pobrany.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` kończy się błędem `error during connect`"
    Błąd taki jak ten:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    oznacza, że silnik Dockera nie działa. Uruchom Docker Desktop, poczekaj na start silnika
    i spróbuj ponownie.

!!! update "Od czasu nagrania filmu"
    Dostępny jest też obraz z ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Ta książka używa obrazu Iron,
    `kaiaai/kaiaai:iron`.

Oprogramowanie jest zainstalowane. Teraz wgrasz firmware i uruchomisz robota.
