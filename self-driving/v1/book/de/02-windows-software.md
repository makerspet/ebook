# 2. Die Software auf einem Windows-PC einrichten

Video (auf Englisch): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Dieses Kapitel hat zwei Teile. Zuerst installierst du die Arduino IDE mit der ESP32-Toolchain und
der Roboter-Firmware und prüfst, ob sich die Firmware kompilieren lässt. Danach installierst du die
PC-Seite, die den Roboter steuert: ROS2 läuft unter Linux, also kommen WSL2, Docker Desktop, ein
X-Server (um Linux-Programme mit grafischer Oberfläche zu sehen) und PowerShell dazu; anschließend
lädst du das Image der Robotersoftware herunter.

Du brauchst einen PC mit Windows 10 (oder neuer), mindestens 8 GB RAM und Internetverbindung, aber
noch nicht den Roboter. Rechne mit großen Downloads und ein paar Neustarts.

!!! note
    Unter Ubuntu Linux springst du stattdessen zu Kapitel 8. Nur für die Simulation (Kapitel 6)
    überspringst du den Arduino-Teil: Installiere WSL2, Docker Desktop, den X-Server und PowerShell
    und lade das Docker-Image herunter.

!!! tip "Welche Arduino IDE?"
    Sowohl Arduino IDE 2.x als auch 1.8.19 funktionieren. Ich empfehle **1.8.19**: Sie ist bewährt
    und eingefroren, ändert sich also nicht unter dir, während mir 2.x einiges Kopfzerbrechen
    bereitet hat. Dieses Kapitel behandelt zuerst 2.x, dann
    [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Arduino IDE 2 installieren

1. Öffne auf arduino.cc **Software** und lade unter **Arduino IDE 2.x** die erste **Windows**-Option
   herunter (Win 10 and newer, 64 bits). Im Video wurde Arduino IDE 2.3.4 verwendet.
   ![Download-Optionen für Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Starte das Installationsprogramm, übernimm die Voreinstellungen und starte die IDE. Wenn die
   Windows-Firewall nachfragt, klicke auf **Allow** (Zulassen).

## Die ESP32-Toolchain von Espressif hinzufügen

Das Gehirn des Roboters ist ein ESP32, daher braucht die IDE den ESP32-Compiler und das SDK von
Espressif.

1. Gehe zu **File → Preferences**. Füge unter **Additional boards manager URLs** diese URL ein und
   klicke auf **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: die Espressif-URL einfügen und auf OK klicken.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Gehe zu **Tools → Board → Boards Manager**.
3. Suche nach `Espressif`. Wähle bei **esp32 by Espressif Systems** die Version **2.0.17**, nicht die
   neueste, und klicke auf **INSTALL**. Schließe dann die IDE.
   ![Version 2.0.17 auswählen.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Seit der Videoaufnahme"
    Bleib beim ESP32-Board-Paket **2.0.17**:

    - Nicht **2.0.15**: Dort ist HardwareSerial defekt, die Firmware kompiliert also, aber der LiDAR
      liefert keine Daten. 2.0.16 oder neuer funktioniert; 2.0.17 wird empfohlen.
    - Nicht **3.x**: Dort wurden `ledcAttachPin`/`ledcSetup` entfernt, die die Firmware verwendet.

## Das Firmware-Projekt des Roboters herunterladen {: #download-the-robot-firmware-project }

1. Öffne [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) und klicke auf
   **Releases**.
   ![Das Repository kaiaai/firmware; Releases steht rechts.](yt:IOQBNl0O_tI@1:34)
2. Klappe im neuesten Release **Assets** auf und lade **Source code (zip)** herunter.
   ![Source code (zip) herunterladen.](yt:IOQBNl0O_tI@1:38)
3. Öffne die ZIP-Datei (zum Zeitpunkt des Schreibens `firmware-0.8.6.zip`) und wechsle in ihren
   Ordner `firmware-*`. Er enthält `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` und ein paar
   Dateien.
   ![Im Ordner firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Kopiere **alles** aus diesem Ordner in deinen Arduino-Sketch-Ordner, meist
   `Documents\Arduino`. Damit installierst du das Firmware-Projekt und die getesteten Versionen der
   Bibliotheken, die es braucht.
   ![Alles in deinen Sketch-Ordner kopieren.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Deinen Sketch-Ordner findest du als **Sketchbook location** unter **File → Preferences**. Mit
    OneDrive kann er wie im Video unter OneDrive liegen.

## Das Plugin für die Arduino IDE installieren

Das Plugin `arduino-spiffs-upload` lädt später die Konfigurationsdateien des Roboters auf den ESP32.

1. Gehe in der ZIP-Datei in `.arduinoIDE` und dann in `plugins`.
2. Kopiere alles darin in den Plugin-Ordner deiner Arduino IDE; lege ihn bei Bedarf an:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Ersetze `YourUserName` durch deinen Windows-Benutzernamen.

    ![arduino-spiffs-upload-1.1.5.vsix in deinen Ordner .arduinoIDE\plugins kopieren.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Die Firmware kompilieren

1. Starte die Arduino IDE. Wenn sie Updates für Bibliotheken oder Boards anbietet, klicke auf
   **LATER**. Neuere Versionen können das Kompilieren kaputt machen.
   ![Bei Update-Angeboten auf LATER klicken.](yt:IOQBNl0O_tI@2:20)
2. Gehe zu **File → Open** und öffne den Sketch `kaiaai-esp32` aus deinem Sketch-Ordner.
3. Klicke auf die Board-Auswahl, wähle **Select other board and port**, suche nach `doit`, wähle
   **DOIT ESP32 DEVKIT V1** und klicke auf **OK**. Zum Kompilieren ist kein Port nötig.
   ![DOIT ESP32 DEVKIT V1 auswählen.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Klicke auf **Verify** (Häkchen). Das Kompilieren kann ein paar Minuten dauern und sollte ohne
   Fehler mit einer Speicherübersicht enden.
   ![Die Firmware ist kompiliert.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Seit der Videoaufnahme"
    Der Library Manager der Arduino IDE 2.x kann die mitgelieferten Bibliotheken `MotorController`
    und `PID` stillschweigend durch gleichnamige Bibliotheken anderer Autoren ersetzen, was Fehler wie
    `use of deleted function MotorController()` oder `ledcAttachPin was not declared` verursacht.
    Verhindere das, indem du die kaiaai-Bibliotheken in `Documents\Arduino\libraries` umbenennst
    (zum Beispiel in `MotorController_kaia`).

!!! tip "Kompilierfehler: `#error This code runs on ESP32`"
    Es ist kein ESP32-Board ausgewählt. Wähle es wie in Schritt 3 aus. Wenn keine ESP32-Boards
    aufgelistet sind, füge zuerst die Espressif-Toolchain hinzu.

## Wenn du Arduino IDE 1.8.19 bevorzugst {: #if-you-prefer-arduino-ide-1-8-19 }

Nutze diesen Weg statt der IDE 2; andernfalls springe zu
[Windows WSL2 installieren](#install-windows-wsl2).

1. Lade auf arduino.cc unter **Software**, Abschnitt **Legacy IDE (1.8.X)**, die
   **Arduino IDE 1.8.19** für Windows herunter (Win 7 and newer). Installiere und starte sie.
   ![Arduino IDE 1.8.19 im Abschnitt Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. Füge unter **File → Preferences** dieselbe Espressif-URL in **Additional Boards Manager URLs**
   ein. Suche unter **Tools → Board → Boards Manager** nach `esp32`, wähle Version **2.0.17** von
   **esp32 by Espressif Systems** und klicke auf **Install**.

<div class="pair" markdown="1">
![File → Preferences in IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Kopiere das Firmware-Projekt nach `Documents\Arduino`, wie unter
   [Das Firmware-Projekt des Roboters herunterladen](#download-the-robot-firmware-project)
   beschrieben. Mit IDE 1.8.19 fügt der kopierte Ordner `tools` den Menüpunkt
   **Tools → ESP32 Sketch Data Upload** hinzu; den Plugin-Schritt überspringst du.
4. Gehe zu **File → Open** und öffne `Documents\Arduino\kaiaai-esp32`.
5. Gehe zu **Tools → Board → ESP32 Arduino** und wähle **ESP32 Dev Module**.
   ![ESP32 Dev Module auswählen.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Klicke auf **Verify**. Das kann ein paar Minuten dauern und sollte ohne Fehler enden.
   ![Kompilieren in Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Windows WSL2 installieren {: #install-windows-wsl2 }

ROS2, die Software, die den Roboter steuert, läuft unter Linux. WSL2 (Windows Subsystem for Linux)
führt Linux auf deinem Windows-PC aus.

1. Klicke auf **Start**, tippe `cmd` und wähle bei **Command Prompt** (Eingabeaufforderung)
   **Run as administrator** (Als Administrator ausführen).
   ![Die Eingabeaufforderung als Administrator ausführen.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Führe diesen Befehl aus und warte, bis er Erfolg meldet:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 installiert; zum Abschluss neu starten.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Starte deinen PC neu.

!!! update "Seit der Videoaufnahme"
    Wenn sich WSL2 nicht installieren lässt, folge Microsofts Anleitung zur Installation und
    Fehlerbehebung von WSL auf learn.microsoft.com. Als letzten Ausweg kannst du Ubuntu in einer
    virtuellen Maschine ausführen (Anhang A), allerdings läuft ROS2 damit nach meiner Erfahrung
    träge.

## Docker Desktop installieren

Docker installiert und startet eine große Sammlung an Robotiksoftware in einem Rutsch.

1. Gehe zu docs.docker.com/desktop/install/windows-install/ und lade
   **Docker Desktop for Windows - x86_64** herunter (für einen typischen PC mit Intel oder AMD).
   ![Das Installationsprogramm für x86_64 herunterladen.](yt:IOQBNl0O_tI@4:54)
2. Starte `Docker Desktop Installer.exe`, lass **Add shortcut to desktop** angehakt und klicke auf
   **OK**.
3. Bei **Installation succeeded** klicke auf **Close and restart**.
   ![Auf Close and restart klicken.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop ist für die private Nutzung kostenlos; die kommerzielle Nutzung in größeren
    Unternehmen erfordert ein kostenpflichtiges Abo.

## Den X-Server installieren

Der X-Server zeigt die grafische Oberfläche der Linux-Robotersoftware, etwa die Kartenansicht, auf
deinem Windows-Desktop an. Im Video wird VcXsrv verwendet.

1. Öffne [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) und klicke auf
   **Download**.
   ![VcXsrv von SourceForge herunterladen.](yt:IOQBNl0O_tI@5:34)
2. Starte das Installationsprogramm `vcxsrv` mit den voreingestellten Komponenten und dem
   voreingestellten Ordner.

## Docker Desktop und den X-Server starten

1. Starte **Docker Desktop** über das Desktop-Symbol. Ein Konto ist nicht nötig: Klicke auf dem
   Anmeldebildschirm und bei der Umfrage auf **Skip**. Sobald die Docker Engine läuft, schließe das
   Fenster; die Engine läuft weiter.

![Die Docker Engine startet.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Starte **XLaunch** vom Desktop. Setze unter **Display settings** die **Display number** auf `0`
   (null), lass **Multiple windows** ausgewählt und klicke auf **Next**. Übernimm die restlichen
   Voreinstellungen und klicke auf **Finish**.
   ![Display number auf 0 setzen.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Starte den X-Server nach jedem Neustart des PCs, bevor du eine grafische Oberfläche des Roboters
    startest. Wenn RViz oder eine andere ROS2-Oberfläche `could not connect to display` meldet, läuft
    der X-Server nicht.

## PowerShell installieren

Die Docker-Befehle für den Roboter gibst du in PowerShell ein.

1. Öffne [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) und klicke auf
   **Releases**.
   ![Die PowerShell-Releases öffnen.](yt:IOQBNl0O_tI@6:22)
2. Lade unter **Assets** des neuesten Release `PowerShell-<version>-win-x64.exe` herunter (im Video
   `PowerShell-7.5.0-win-x64.exe`).
   ![Das Asset win-x64.exe herunterladen.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Starte das Installationsprogramm.
4. Klicke auf **Start**, tippe `powershell` und starte **PowerShell 7 (x64)**. Hefte es an die
   Taskleiste an.
   ![PowerShell 7 (x64), nicht das ältere Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Das Image der Robotersoftware herunterladen

1. Achte darauf, dass Docker Desktop läuft.
2. Gib in PowerShell ein:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull in PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Das Image ist groß. Wenn der Download fertig ist, zeigt PowerShell
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Das Image ist heruntergeladen.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` schlägt mit `error during connect` fehl"
    Ein Fehler wie dieser:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    bedeutet, dass die Docker Engine nicht läuft. Starte Docker Desktop, warte auf die Engine und
    versuche es erneut.

!!! update "Seit der Videoaufnahme"
    Es gibt auch ein Image für ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Dieses Buch verwendet das
    Iron-Image, `kaiaai/kaiaai:iron`.

Die Software ist installiert. Als Nächstes lädst du die Firmware hoch und nimmst den Roboter in
Betrieb.
