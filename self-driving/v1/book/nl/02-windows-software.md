# 2. De software installeren op een Windows-pc

Video (in het Engels): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Dit hoofdstuk bestaat uit twee helften. Eerst installeer je de Arduino IDE met de ESP32-toolchain en
de firmware van de robot, en controleer je dat de firmware compileert. Daarna installeer je het
pc-deel dat de robot aanstuurt: ROS2 draait op Linux, dus je voegt WSL2, Docker Desktop, een X-server
(om grafische Linux-programma's te zien) en PowerShell toe, en downloadt dan de image met de
robotsoftware.

Je hebt een pc met Windows 10 (of nieuwer), minstens 8 GB RAM en een internetverbinding nodig, maar
nog niet de robot. Reken op grote downloads en een paar keer opnieuw opstarten.

!!! note
    Op Ubuntu Linux ga je in plaats daarvan naar hoofdstuk 8. Wil je alleen simuleren (hoofdstuk 6),
    sla dan het Arduino-deel over: installeer WSL2, Docker Desktop, de X-server en PowerShell, en
    download de Docker-image.

!!! tip "Welke Arduino IDE?"
    Zowel Arduino IDE 2.x als 1.8.19 werkt. Ik raad **1.8.19** aan: beproefd en bevroren, dus hij
    verandert niet onder je handen, terwijl 2.x me wat hoofdpijn heeft bezorgd. Dit hoofdstuk
    behandelt eerst 2.x en daarna [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Arduino IDE 2 installeren

1. Open op arduino.cc **Software** en download onder **Arduino IDE 2.x** de eerste **Windows**-optie
   (Win 10 and newer, 64 bits). De video gebruikte Arduino IDE 2.3.4.
   ![Downloadopties van Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Start het installatieprogramma, accepteer de standaardinstellingen en start de IDE. Vraagt
   Windows Firewall erom, klik dan op **Allow**.

## De ESP32-toolchain van Espressif toevoegen

Het brein van de robot is een ESP32, dus de IDE heeft de ESP32-compiler en -SDK van Espressif nodig.

1. Ga naar **File → Preferences**. Plak deze URL in **Additional boards manager URLs** en klik op
   **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: plak de URL van Espressif en klik op OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Ga naar **Tools → Board → Boards Manager**.
3. Zoek op `Espressif`. Kies bij **esp32 by Espressif Systems** versie **2.0.17**, niet de
   nieuwste, en klik op **INSTALL**. Sluit daarna de IDE.
   ![Kies versie 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Sinds de video-opname"
    Blijf bij ESP32-boardpakket **2.0.17**:

    - Niet **2.0.15**: de HardwareSerial daarvan is kapot, dus de firmware compileert, maar de LiDAR
      levert geen data. 2.0.16 of nieuwer werkt; 2.0.17 is aanbevolen.
    - Niet **3.x**: daaruit zijn `ledcAttachPin`/`ledcSetup` verwijderd, die de firmware gebruikt.

## Het firmwareproject van de robot downloaden {: #download-the-robot-firmware-project }

1. Ga naar [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) en klik op
   **Releases**.
   ![De repository kaiaai/firmware; Releases staat rechts.](yt:IOQBNl0O_tI@1:34)
2. Klap in de nieuwste release **Assets** open en download **Source code (zip)**.
   ![Download Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Open de ZIP (op het moment van schrijven `firmware-0.8.6.zip`) en ga naar de map `firmware-*`
   daarin. Die bevat `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` en een paar bestanden.
   ![In de map firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Kopieer **alles** in die map naar je Arduino-sketchmap, meestal `Documents\Arduino`. Zo
   installeer je het firmwareproject en de geteste versies van de bibliotheken die het nodig heeft.
   ![Kopieer alles naar je sketchmap.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Je sketchmap staat als **Sketchbook location** in **File → Preferences**. Met OneDrive kan hij
    onder OneDrive staan, zoals in de video.

## De plug-in voor de Arduino IDE installeren

De plug-in `arduino-spiffs-upload` uploadt later de configuratiebestanden van de robot naar de ESP32.

1. Ga in de ZIP naar `.arduinoIDE` en dan naar `plugins`.
2. Kopieer alles daarin naar de plug-inmap van je Arduino IDE; maak die aan als hij nog niet bestaat:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Vervang `YourUserName` door je Windows-gebruikersnaam.

    ![Kopieer arduino-spiffs-upload-1.1.5.vsix naar je map .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## De firmware compileren

1. Start de Arduino IDE. Biedt hij updates van bibliotheken of boards aan, klik dan op **LATER**.
   Nieuwere versies kunnen het compileren breken.
   ![Klik op LATER bij updates.](yt:IOQBNl0O_tI@2:20)
2. Ga naar **File → Open** en open de sketch `kaiaai-esp32` uit je sketchmap.
3. Klik op de boardkiezer, kies **Select other board and port**, zoek op `doit`, selecteer
   **DOIT ESP32 DEVKIT V1** en klik op **OK**. Om te compileren is geen poort nodig.
   ![Selecteer DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Klik op **Verify** (het vinkje). Compileren kan een paar minuten duren en hoort te eindigen
   zonder fouten, met een geheugenoverzicht.
   ![De firmware is gecompileerd.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Sinds de video-opname"
    De Library Manager van Arduino IDE 2.x kan de meegeleverde bibliotheken `MotorController` en
    `PID` ongemerkt vervangen door bibliotheken met dezelfde naam van andere auteurs, met fouten als
    `use of deleted function MotorController()` of `ledcAttachPin was not declared` als gevolg.
    Voorkom dit door de kaiaai-bibliotheken in `Documents\Arduino\libraries` een andere naam te geven
    (bijvoorbeeld `MotorController_kaia`).

!!! tip "Compileerfout: `#error This code runs on ESP32`"
    Er is geen ESP32-board geselecteerd. Selecteer het zoals in stap 3. Staan er geen ESP32-boards in
    de lijst, voeg dan eerst de toolchain van Espressif toe.

## Als je liever Arduino IDE 1.8.19 gebruikt {: #if-you-prefer-arduino-ide-1-8-19 }

Gebruik dit in plaats van IDE 2; ga anders door naar [WSL2 installeren op Windows](#install-windows-wsl2).

1. Download op arduino.cc **Software**, onder **Legacy IDE (1.8.X)**, **Arduino IDE 1.8.19** voor
   Windows (Win 7 and newer). Installeer en start hem.
   ![Arduino IDE 1.8.19 in de sectie Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. Plak in **File → Preferences** dezelfde URL van Espressif in **Additional Boards Manager URLs**.
   Zoek in **Tools → Board → Boards Manager** op `esp32`, kies versie **2.0.17** van
   **esp32 by Espressif Systems** en klik op **Install**.

<div class="pair" markdown="1">
![File → Preferences in IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Kopieer het firmwareproject naar `Documents\Arduino` zoals in
   [Het firmwareproject van de robot downloaden](#download-the-robot-firmware-project). Met IDE
   1.8.19 voegt de gekopieerde map `tools` **Tools → ESP32 Sketch Data Upload** toe; sla de stap met
   de plug-in over.
4. Ga naar **File → Open** en open `Documents\Arduino\kaiaai-esp32`.
5. Ga naar **Tools → Board → ESP32 Arduino** en selecteer **ESP32 Dev Module**.
   ![Selecteer ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Klik op **Verify**. Dat kan een paar minuten duren en hoort zonder fouten te eindigen.
   ![Compileren in Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## WSL2 installeren op Windows {: #install-windows-wsl2 }

ROS2, de software die de robot aanstuurt, draait op Linux. WSL2 (Windows Subsystem for Linux) laat
Linux draaien op je Windows-pc.

1. Klik op **Start**, typ `cmd` en kies bij **Command Prompt** voor **Run as administrator**.
   ![Command Prompt als administrator uitvoeren.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Voer dit commando uit en wacht tot het meldt dat het gelukt is:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 geïnstalleerd; start opnieuw op om af te ronden.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Start je pc opnieuw op.

!!! update "Sinds de video-opname"
    Lukt het installeren van WSL2 niet, volg dan de instructies van Microsoft voor het installeren
    van WSL en het oplossen van problemen op learn.microsoft.com. Als laatste redmiddel kun je
    Ubuntu in een virtuele machine draaien (bijlage A), al maakt dat ROS2 in mijn ervaring traag.

## Docker Desktop installeren

Docker installeert en draait in één keer een grote verzameling roboticasoftware.

1. Ga naar docs.docker.com/desktop/install/windows-install/ en download
   **Docker Desktop for Windows - x86_64** (voor een gewone pc met Intel of AMD).
   ![Download het installatieprogramma voor x86_64.](yt:IOQBNl0O_tI@4:54)
2. Start `Docker Desktop Installer.exe`, laat **Add shortcut to desktop** aangevinkt en klik op **OK**.
3. Klik bij **Installation succeeded** op **Close and restart**.
   ![Klik op Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop is gratis voor persoonlijk gebruik; voor commercieel gebruik in grotere bedrijven
    is een betaald abonnement nodig.

## De X-server installeren

De X-server toont de grafische interface van de Linux-robotsoftware, zoals de kaartweergave, op je
Windows-bureaublad. De video gebruikt VcXsrv.

1. Ga naar [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) en klik op
   **Download**.
   ![Download VcXsrv van SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Start het installatieprogramma `vcxsrv` met de standaardonderdelen en -map.

## Docker Desktop en de X-server starten

1. Start **Docker Desktop** via het pictogram op je bureaublad. Een account is niet nodig: klik op
   **Skip** in het aanmeldscherm en bij de enquête. Zodra Docker Engine gestart is, sluit je het
   venster; de engine blijft draaien.

![De Docker Engine start.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Start **XLaunch** vanaf je bureaublad. Zet bij **Display settings** het **Display number** op `0`
   (nul), laat **Multiple windows** staan en klik op **Next**. Accepteer de overige
   standaardinstellingen en klik op **Finish**.
   ![Zet Display number op 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Start de X-server na elke herstart van de pc, voordat je een grafisch robotprogramma start.
    Meldt RViz of een andere grafische ROS2-toepassing `could not connect to display`, dan draait de
    X-server niet.

## PowerShell installeren

De Docker-commando's voor de robot typ je in PowerShell.

1. Ga naar [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) en klik op
   **Releases**.
   ![Open de releases van PowerShell.](yt:IOQBNl0O_tI@6:22)
2. Download in de **Assets** van de nieuwste release `PowerShell-<version>-win-x64.exe` (in de
   video `PowerShell-7.5.0-win-x64.exe`).
   ![Download het bestand win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Start het installatieprogramma.
4. Klik op **Start**, typ `powershell` en start **PowerShell 7 (x64)**. Maak hem vast aan de taakbalk.
   ![PowerShell 7 (x64), niet de oudere Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## De image met de robotsoftware downloaden

1. Zorg dat Docker Desktop draait.
2. Typ in PowerShell:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull in PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. De image is groot. Als het downloaden klaar is, toont PowerShell
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![De image is gedownload.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` mislukt met `error during connect`"
    Een fout als deze:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    betekent dat de Docker-engine niet draait. Start Docker Desktop, wacht op de engine en probeer
    het opnieuw.

!!! update "Sinds de video-opname"
    Er is ook een ROS2 Jazzy-image, `kaiaai/kaiaai:jazzy`. Dit boek gebruikt de Iron-image,
    `kaiaai/kaiaai:iron`.

De software is geïnstalleerd. Hierna upload je de firmware en neem je de robot in gebruik.
