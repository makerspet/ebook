# 2. Instalați software-ul pe un PC cu Windows

Videoclip (în engleză): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Acest capitol are două părți. Mai întâi instalați Arduino IDE cu toolchain-ul ESP32 și firmware-ul
robotului și verificați că firmware-ul se compilează. Apoi instalați partea de pe PC care comandă
robotul: ROS2 rulează pe Linux, așa că adăugați WSL2, Docker Desktop, un server X (ca să vedeți
programele Linux cu interfață grafică) și PowerShell, apoi descărcați imaginea cu software-ul
robotului.

Aveți nevoie de un PC cu Windows 10 (sau mai nou), cu cel puțin 8 GB de RAM și conexiune la
internet, dar nu și de robot. Pregătiți-vă pentru descărcări mari și câteva reporniri.

!!! note
    Pe Ubuntu Linux, treceți direct la capitolul 8. Doar pentru simulare (capitolul 6), săriți
    partea despre Arduino: instalați WSL2, Docker Desktop, serverul X și PowerShell și descărcați
    imaginea Docker.

!!! tip "Ce Arduino IDE alegeți?"
    Funcționează atât Arduino IDE 2.x, cât și 1.8.19. Vă recomand **1.8.19**: este verificat în
    timp și înghețat, deci nu se schimbă sub mâna dumneavoastră, în timp ce 2.x mi-a dat câteva
    bătăi de cap. Capitolul acoperă mai întâi 2.x, apoi [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Instalați Arduino IDE 2

1. Pe arduino.cc, deschideți **Software** și, la **Arduino IDE 2.x**, descărcați prima opțiune
   **Windows** (Win 10 and newer, 64 bits). În videoclip am folosit Arduino IDE 2.3.4.
   ![Opțiunile de descărcare pentru Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Rulați programul de instalare, acceptați setările implicite și porniți IDE-ul. Dacă Windows
   Firewall vă întreabă, faceți clic pe **Allow**.

## Adăugați toolchain-ul Espressif ESP32

Creierul robotului este un ESP32, așa că IDE-ul are nevoie de compilatorul și SDK-ul ESP32 de la
Espressif.

1. Mergeți la **File → Preferences**. În **Additional boards manager URLs**, lipiți acest URL și
   faceți clic pe **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: lipiți URL-ul Espressif și faceți clic pe OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Mergeți la **Tools → Board → Boards Manager**.
3. Căutați `Espressif`. La **esp32 by Espressif Systems**, selectați versiunea **2.0.17**, nu pe
   cea mai nouă, și faceți clic pe **INSTALL**. Apoi închideți IDE-ul.
   ![Selectați versiunea 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "De la înregistrarea videoclipului"
    Rămâneți la pachetul de plăci ESP32 **2.0.17**:

    - Nu **2.0.15**: HardwareSerial este defect în această versiune, așa că firmware-ul se compilează,
      dar LiDAR-ul nu trimite date. 2.0.16 sau mai nou funcționează; se recomandă 2.0.17.
    - Nu **3.x**: a eliminat `ledcAttachPin`/`ledcSetup`, pe care le folosește firmware-ul.

## Descărcați proiectul firmware-ului robotului {: #download-the-robot-firmware-project }

1. Deschideți [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) și faceți clic pe
   **Releases**.
   ![Repository-ul kaiaai/firmware; Releases se află în dreapta.](yt:IOQBNl0O_tI@1:34)
2. În cea mai recentă versiune, extindeți **Assets** și descărcați **Source code (zip)**.
   ![Descărcați Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Deschideți arhiva ZIP (`firmware-0.8.6.zip` la momentul scrierii) și intrați în folderul ei
   `firmware-*`. Acesta conține `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` și câteva fișiere.
   ![Conținutul folderului firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Copiați **tot** conținutul acestui folder în folderul de sketch-uri Arduino, de obicei
   `Documents\Arduino`. Astfel instalați proiectul firmware-ului și versiunile testate ale
   bibliotecilor de care are nevoie.
   ![Copiați totul în folderul de sketch-uri.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Folderul de sketch-uri apare ca **Sketchbook location** în **File → Preferences**. Dacă folosiți
    OneDrive, se poate afla în OneDrive, ca în videoclip.

## Instalați pluginul pentru Arduino IDE

Pluginul `arduino-spiffs-upload` va încărca mai târziu fișierele de configurare ale robotului în
ESP32.

1. În arhiva ZIP, intrați în `.arduinoIDE`, apoi în `plugins`.
2. Copiați tot conținutul în folderul de pluginuri al Arduino IDE, creându-l dacă e nevoie:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Înlocuiți `YourUserName` cu numele dumneavoastră de utilizator Windows.

    ![Copiați arduino-spiffs-upload-1.1.5.vsix în folderul .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Compilați firmware-ul

1. Porniți Arduino IDE. Dacă vă oferă actualizări de biblioteci sau de plăci, faceți clic pe
   **LATER**. Versiunile mai noi pot strica compilarea.
   ![Faceți clic pe LATER la ofertele de actualizare.](yt:IOQBNl0O_tI@2:20)
2. Mergeți la **File → Open** și deschideți sketch-ul `kaiaai-esp32` din folderul de sketch-uri.
3. Faceți clic pe selectorul de plăci, alegeți **Select other board and port**, căutați `doit`,
   selectați **DOIT ESP32 DEVKIT V1** și faceți clic pe **OK**. Pentru compilare nu e nevoie de
   port.
   ![Selectați DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Faceți clic pe **Verify** (bifa). Compilarea poate dura câteva minute și trebuie să se termine
   fără erori, cu un rezumat al memoriei.
   ![Firmware-ul s-a compilat.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "De la înregistrarea videoclipului"
    Library Manager din Arduino IDE 2.x poate înlocui pe tăcute bibliotecile incluse `MotorController`
    și `PID` cu biblioteci cu același nume de la alți autori, ceea ce produce erori ca
    `use of deleted function MotorController()` sau `ledcAttachPin was not declared`. Preveniți
    acest lucru redenumind bibliotecile kaiaai din `Documents\Arduino\libraries` (de exemplu în
    `MotorController_kaia`).

!!! tip "Eroare de compilare: `#error This code runs on ESP32`"
    Nu este selectată nicio placă ESP32. Selectați-o ca la pasul 3. Dacă nu apare nicio placă ESP32
    în listă, adăugați mai întâi toolchain-ul Espressif.

## Dacă preferați Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Folosiți-l în locul IDE 2; altfel, treceți la [Instalați WSL2 pe Windows](#install-windows-wsl2).

1. Pe arduino.cc, la **Software**, în secțiunea **Legacy IDE (1.8.X)**, descărcați **Arduino IDE
   1.8.19** pentru Windows (Win 7 and newer). Instalați-l și porniți-l.
   ![Arduino IDE 1.8.19 în secțiunea Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. În **File → Preferences**, lipiți același URL Espressif în **Additional Boards Manager URLs**.
   În **Tools → Board → Boards Manager**, căutați `esp32`, selectați versiunea **2.0.17** a
   **esp32 by Espressif Systems** și faceți clic pe **Install**.

<div class="pair" markdown="1">
![File → Preferences în IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Copiați proiectul firmware-ului în `Documents\Arduino` ca la
   [Descărcați proiectul firmware-ului robotului](#download-the-robot-firmware-project). Cu IDE
   1.8.19, folderul `tools` copiat adaugă **Tools → ESP32 Sketch Data Upload**; săriți pasul cu
   pluginul.
4. Mergeți la **File → Open** și deschideți `Documents\Arduino\kaiaai-esp32`.
5. Mergeți la **Tools → Board → ESP32 Arduino** și selectați **ESP32 Dev Module**.
   ![Selectați ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Faceți clic pe **Verify**. Poate dura câteva minute și trebuie să se termine fără erori.
   ![Compilarea în Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Instalați WSL2 pe Windows {: #install-windows-wsl2 }

ROS2, software-ul care comandă robotul, rulează pe Linux. WSL2 (Windows Subsystem for Linux)
rulează Linux pe PC-ul dumneavoastră cu Windows.

1. Faceți clic pe **Start**, tastați `cmd` și, la **Command Prompt**, alegeți **Run as
   administrator**.
   ![Rulați Command Prompt ca administrator.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Rulați această comandă și așteptați până raportează reușita:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 instalat; reporniți ca să se termine instalarea.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Reporniți PC-ul.

!!! update "De la înregistrarea videoclipului"
    Dacă WSL2 nu se instalează, urmați instrucțiunile Microsoft de instalare și depanare WSL de pe
    learn.microsoft.com. Ca ultimă soluție, rulați Ubuntu într-o mașină virtuală (anexa A), deși,
    din experiența mea, ROS2 merge greoi așa.

## Instalați Docker Desktop

Docker instalează și rulează dintr-o dată o colecție mare de software pentru robotică.

1. Mergeți la docs.docker.com/desktop/install/windows-install/ și descărcați
   **Docker Desktop for Windows - x86_64** (pentru un PC obișnuit cu Intel sau AMD).
   ![Descărcați programul de instalare x86_64.](yt:IOQBNl0O_tI@4:54)
2. Rulați `Docker Desktop Installer.exe`, lăsați bifat **Add shortcut to desktop** și faceți clic
   pe **OK**.
3. La **Installation succeeded**, faceți clic pe **Close and restart**.
   ![Faceți clic pe Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop este gratuit pentru uz personal; utilizarea comercială în întreprinderile mai
    mari necesită un abonament plătit.

## Instalați serverul X

Serverul X afișează interfața grafică a software-ului Linux al robotului, de exemplu vizualizarea
hărții, pe desktopul Windows. În videoclip folosesc VcXsrv.

1. Deschideți [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) și
   faceți clic pe **Download**.
   ![Descărcați VcXsrv de pe SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Rulați programul de instalare `vcxsrv` cu componentele și folderul implicite.

## Porniți Docker Desktop și serverul X

1. Porniți **Docker Desktop** din pictograma de pe desktop. Nu e nevoie de cont: faceți clic pe
   **Skip** la ecranul de autentificare și la chestionar. După ce Docker Engine a pornit, închideți
   fereastra; motorul rămâne pornit.

![Pornirea Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Porniți **XLaunch** de pe desktop. La **Display settings**, setați **Display number** la `0`
   (zero), păstrați **Multiple windows** și faceți clic pe **Next**. Acceptați restul setărilor
   implicite și faceți clic pe **Finish**.
   ![Setați Display number la 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Porniți serverul X după fiecare repornire a PC-ului, înainte de a deschide orice interfață
    grafică a robotului. Dacă RViz sau altă interfață grafică ROS2 raportează
    `could not connect to display`, serverul X nu rulează.

## Instalați PowerShell

Veți tasta comenzile Docker ale robotului în PowerShell.

1. Deschideți [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) și
   faceți clic pe **Releases**.
   ![Deschideți versiunile PowerShell.](yt:IOQBNl0O_tI@6:22)
2. La **Assets** din cea mai recentă versiune, descărcați `PowerShell-<version>-win-x64.exe` (în
   videoclip, `PowerShell-7.5.0-win-x64.exe`).
   ![Descărcați fișierul win-x64.exe din Assets.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Rulați programul de instalare.
4. Faceți clic pe **Start**, tastați `powershell` și porniți **PowerShell 7 (x64)**. Fixați-l în
   bara de activități.
   ![PowerShell 7 (x64), nu vechiul Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Descărcați imaginea cu software-ul robotului

1. Asigurați-vă că Docker Desktop rulează.
2. În PowerShell, tastați:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull în PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Imaginea este mare. La final, PowerShell afișează
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Imaginea s-a descărcat.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` eșuează cu `error during connect`"
    O eroare ca aceasta:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    înseamnă că motorul Docker nu rulează. Porniți Docker Desktop, așteptați să pornească motorul
    și încercați din nou.

!!! update "De la înregistrarea videoclipului"
    Este disponibilă și o imagine ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Această carte folosește
    imaginea Iron, `kaiaai/kaiaai:iron`.

Software-ul este instalat. În continuare, veți încărca firmware-ul și veți pune robotul în
funcțiune.
