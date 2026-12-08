# 2. Telepítsd a szoftvereket Windows PC-re

Videó (angolul): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Ez a fejezet két részből áll. Először telepíted az Arduino IDE-t az ESP32-es fejlesztőeszközökkel
és a robot firmware-ével, és ellenőrzöd, hogy a firmware lefordul-e. Utána a robotot vezérlő PC-s
oldalt telepíted: a ROS2 Linuxon fut, ezért felteszed a WSL2-t, a Docker Desktopot, egy X-szervert
(hogy lásd a linuxos grafikus programokat) és a PowerShellt, majd letöltöd a robotszoftver image-ét.

Ehhez egy legalább 8 GB RAM-mal és internetkapcsolattal rendelkező, Windows 10 (vagy újabb)
rendszerű PC kell, a robot viszont még nem. Számíts nagy letöltésekre és néhány újraindításra.

!!! note
    Ubuntu Linuxon ehelyett ugorj a 8. fejezetre. Ha csak szimulációt futtatnál (6. fejezet), hagyd
    ki az Arduinós részt: telepítsd a WSL2-t, a Docker Desktopot, az X-szervert és a PowerShellt,
    majd töltsd le a Docker-image-et.

!!! tip "Melyik Arduino IDE?"
    Az Arduino IDE 2.x és az 1.8.19 is működik. Én az **1.8.19**-et ajánlom: kipróbált, bevált és
    befagyasztott, így nem változik meg a kezed alatt, a 2.x-szel viszont volt némi fejfájásom. A
    fejezet először a 2.x-et mutatja be, aztán az [1.8.19-et](#if-you-prefer-arduino-ide-1-8-19).

## Telepítsd az Arduino IDE 2-t

1. Az arduino.cc oldalon nyisd meg a **Software** menüt, és az **Arduino IDE 2.x** alatt töltsd le
   az első **Windows** lehetőséget (Win 10 and newer, 64 bits). A videóban az Arduino IDE 2.3.4 szerepel.
   ![Az Arduino IDE 2 letöltési lehetőségei.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Futtasd a telepítőt, fogadd el az alapértelmezéseket, és indítsd el az IDE-t. Ha a Windows
   tűzfal rákérdez, kattints az **Allow** (Engedélyezés) gombra.

## Add hozzá az Espressif ESP32 fejlesztőeszközeit

A robot agya egy ESP32, ezért az IDE-nek szüksége van az Espressif ESP32-fordítójára és SDK-jára.

1. Nyisd meg a **File → Preferences** menüt. Az **Additional boards manager URLs** mezőbe illeszd be
   ezt az URL-t, és kattints az **OK** gombra:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: illeszd be az Espressif URL-t, és kattints az OK gombra.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Nyisd meg a **Tools → Board → Boards Manager** menüt.
3. Keress rá az `Espressif` szóra. Az **esp32 by Espressif Systems** csomagnál a **2.0.17**-es
   verziót válaszd, ne a legújabbat, és kattints az **INSTALL** gombra. Utána zárd be az IDE-t.
   ![Válaszd a 2.0.17-es verziót.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "A videó felvétele óta"
    Maradj az ESP32 panelcsomag **2.0.17**-es verziójánál:

    - Ne a **2.0.15**-öt: abban hibás a HardwareSerial, így a firmware lefordul, de a LiDAR nem ad
      adatot. A 2.0.16 és az újabbak működnek; a 2.0.17 az ajánlott.
    - Ne a **3.x**-et: abból kikerült a `ledcAttachPin`/`ledcSetup`, amelyet a firmware használ.

## Töltsd le a robot firmware-projektjét {: #download-the-robot-firmware-project }

1. Nyisd meg a [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) oldalt, és kattints a
   **Releases** linkre.
   ![A kaiaai/firmware tároló; a Releases a jobb oldalon van.](yt:IOQBNl0O_tI@1:34)
2. A legújabb kiadásnál nyisd le az **Assets** részt, és töltsd le a **Source code (zip)** fájlt.
   ![Töltsd le a Source code (zip) fájlt.](yt:IOQBNl0O_tI@1:38)
3. Nyisd meg a ZIP-et (e sorok írásakor `firmware-0.8.6.zip`), és lépj be a `firmware-*` mappájába.
   Ebben van a `.arduinoIDE`, a `kaiaai-esp32`, a `libraries`, a `tools` és néhány fájl.
   ![A firmware-* mappa tartalma.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Másold a mappa **teljes tartalmát** az Arduino sketchmappádba, ez általában a
   `Documents\Arduino`. Ezzel telepíted a firmware-projektet és az általa használt könyvtárak
   kipróbált verzióit.
   ![Másolj mindent a sketchmappádba.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    A sketchmappádat a **File → Preferences** ablakban a **Sketchbook location** mező mutatja.
    OneDrive használatakor a OneDrive alatt lehet, ahogy a videóban is.

## Telepítsd az Arduino IDE bővítményt

Az `arduino-spiffs-upload` bővítmény tölti majd fel a robot konfigurációs fájljait az ESP32-re.

1. A ZIP-ben lépj be a `.arduinoIDE`, majd a `plugins` mappába.
2. Másold a teljes tartalmát az Arduino IDE bővítménymappájába (ha nincs ilyen, hozd létre):

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    A `YourUserName` helyére a windowsos felhasználóneved kerüljön.

    ![Másold az arduino-spiffs-upload-1.1.5.vsix fájlt a .arduinoIDE\plugins mappádba.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Fordítsd le a firmware-t

1. Indítsd el az Arduino IDE-t. Ha könyvtár- vagy panelfrissítést ajánl, kattints a **LATER**
   (Később) gombra. Az újabb verziók elronthatják a fordítást.
   ![A frissítési ajánlatoknál kattints a LATER gombra.](yt:IOQBNl0O_tI@2:20)
2. A **File → Open** menüvel nyisd meg a `kaiaai-esp32` sketchet a sketchmappádból.
3. Kattints a panelválasztóra, válaszd a **Select other board and port** lehetőséget, keress rá a
   `doit` szóra, jelöld ki a **DOIT ESP32 DEVKIT V1** panelt, és kattints az **OK** gombra. A
   fordításhoz nem kell port.
   ![Válaszd a DOIT ESP32 DEVKIT V1 panelt.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Kattints a **Verify** (pipa) gombra. A fordítás néhány percig is eltarthat, és hiba nélkül, egy
   memóriaösszesítővel kell véget érnie.
   ![A firmware lefordult.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "A videó felvétele óta"
    Az Arduino IDE 2.x könyvtárkezelője (Library Manager) szó nélkül lecserélheti a mellékelt
    `MotorController` és `PID` könyvtárakat más szerzők azonos nevű könyvtáraira, ami olyan
    hibákat okoz, mint a `use of deleted function MotorController()` vagy a
    `ledcAttachPin was not declared`. Ezt úgy előzheted meg, ha átnevezed a kaiaai könyvtárakat a
    `Documents\Arduino\libraries` mappában (például `MotorController_kaia` névre).

!!! tip "Fordítási hiba: `#error This code runs on ESP32`"
    Nincs ESP32-panel kiválasztva. Válaszd ki a 3. lépés szerint. Ha egyetlen ESP32-panel sem
    jelenik meg a listában, előbb add hozzá az Espressif fejlesztőeszközeit.

## Ha inkább az Arduino IDE 1.8.19-et használnád {: #if-you-prefer-arduino-ide-1-8-19 }

Ezt az IDE 2 helyett használd; különben ugorj a [WSL2 telepítése Windowsra](#install-windows-wsl2)
részhez.

1. Az arduino.cc **Software** oldalán, a **Legacy IDE (1.8.X)** alatt töltsd le az
   **Arduino IDE 1.8.19**-et Windowsra (Win 7 and newer). Telepítsd és indítsd el.
   ![Az Arduino IDE 1.8.19 a Legacy IDE részben.](yt:IOQBNl0O_tI@2:56)
2. A **File → Preferences** ablakban illeszd be ugyanazt az Espressif URL-t az
   **Additional Boards Manager URLs** mezőbe. A **Tools → Board → Boards Manager** ablakban keress
   rá az `esp32` szóra, válaszd az **esp32 by Espressif Systems** **2.0.17**-es verzióját, és
   kattints az **Install** gombra.

<div class="pair" markdown="1">
![File → Preferences az IDE 1.8.19-ben.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Másold a firmware-projektet a `Documents\Arduino` mappába, ahogy a
   [Töltsd le a robot firmware-projektjét](#download-the-robot-firmware-project) részben. Az
   IDE 1.8.19-ben a bemásolt `tools` mappa hozzáadja a **Tools → ESP32 Sketch Data Upload**
   menüpontot; a bővítményes lépést hagyd ki.
4. A **File → Open** menüvel nyisd meg a `Documents\Arduino\kaiaai-esp32` sketchet.
5. A **Tools → Board → ESP32 Arduino** menüben válaszd az **ESP32 Dev Module** panelt.
   ![Válaszd az ESP32 Dev Module panelt.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Kattints a **Verify** gombra. Néhány percig is eltarthat, és hiba nélkül kell véget érnie.
   ![Fordítás az Arduino IDE 1.8.19-ben.](yt:IOQBNl0O_tI@4:16)

## Telepítsd a WSL2-t Windowsra {: #install-windows-wsl2 }

A robotot vezérlő szoftver, a ROS2, Linuxon fut. A WSL2 (Windows Subsystem for Linux) Linuxot
futtat a windowsos PC-den.

1. Kattints a **Start** gombra, írd be: `cmd`, és a **Command Prompt** (Parancssor) elemnél válaszd
   a **Run as administrator** (Futtatás rendszergazdaként) lehetőséget.
   ![Futtasd a parancssort rendszergazdaként.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Futtasd ezt a parancsot, és várd meg, amíg sikeres telepítést jelez:

    ```
    wsl --install --no-distribution
    ```

    ![A WSL2 települt; a befejezéshez indítsd újra a gépet.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Indítsd újra a PC-t.

!!! update "A videó felvétele óta"
    Ha a WSL2 telepítése nem sikerül, kövesd a Microsoft WSL-telepítési és hibaelhárítási
    útmutatóját a learn.microsoft.com oldalon. Végső megoldásként futtasd az Ubuntut virtuális gépen
    (A függelék), bár tapasztalatom szerint így a ROS2 akadozik.

## Telepítsd a Docker Desktopot

A Docker egy lépésben telepít és futtat egy nagy robotikai szoftvergyűjteményt.

1. Nyisd meg a docs.docker.com/desktop/install/windows-install/ oldalt, és töltsd le a
   **Docker Desktop for Windows - x86_64** telepítőt (egy szokásos Intel vagy AMD PC-hez).
   ![Töltsd le az x86_64-es telepítőt.](yt:IOQBNl0O_tI@4:54)
2. Futtasd a `Docker Desktop Installer.exe` fájlt, hagyd bejelölve az **Add shortcut to desktop**
   lehetőséget, és kattints az **OK** gombra.
3. Az **Installation succeeded** üzenetnél kattints a **Close and restart** gombra.
   ![Kattints a Close and restart gombra.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    A Docker Desktop személyes használatra ingyenes; nagyobb vállalatok kereskedelmi használatához
    fizetős előfizetés kell.

## Telepítsd az X-szervert

Az X-szerver jeleníti meg a linuxos robotszoftver grafikus felületét, például a térképnézetet, a
windowsos asztalodon. A videó a VcXsrv-t használja.

1. Nyisd meg a [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) oldalt,
   és kattints a **Download** gombra.
   ![Töltsd le a VcXsrv-t a SourceForge-ról.](yt:IOQBNl0O_tI@5:34)
2. Futtasd a `vcxsrv` telepítőt az alapértelmezett összetevőkkel és mappával.

## Indítsd el a Docker Desktopot és az X-szervert

1. Indítsd el a **Docker Desktopot** az asztali ikonjáról. Fiók nem kell: a bejelentkezési
   képernyőn és a kérdőívnél kattints a **Skip** gombra. Amikor a Docker Engine elindult, zárd be
   az ablakot; a motor tovább fut.

![A Docker Engine indul.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Indítsd el az **XLaunch** programot az asztalodról. A **Display settings** lapon a
   **Display number** értékét állítsd `0`-ra (nullára), hagyd a **Multiple windows** beállítást,
   és kattints a **Next** gombra. A többi alapértelmezést fogadd el, és kattints a **Finish**
   gombra.
   ![Állítsd a Display number értékét 0-ra.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Minden újraindítás után indítsd el az X-szervert, mielőtt bármelyik grafikus robotprogramot
    elindítanád. Ha az RViz vagy egy másik ROS2-es grafikus program `could not connect to display`
    hibát jelez, nem fut az X-szerver.

## Telepítsd a PowerShellt

A robot Docker-parancsait a PowerShellben fogod begépelni.

1. Nyisd meg a [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell)
   oldalt, és kattints a **Releases** linkre.
   ![Nyisd meg a PowerShell kiadásait.](yt:IOQBNl0O_tI@6:22)
2. A legújabb kiadás **Assets** részében töltsd le a `PowerShell-<version>-win-x64.exe` fájlt (a
   videóban `PowerShell-7.5.0-win-x64.exe`).
   ![Töltsd le a win-x64.exe fájlt.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Futtasd a telepítőt.
4. Kattints a **Start** gombra, írd be: `powershell`, és indítsd el a **PowerShell 7 (x64)**
   programot. Rögzítsd a tálcára.
   ![PowerShell 7 (x64), nem a régebbi Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Töltsd le a robotszoftver image-ét

1. Ellenőrizd, hogy fut-e a Docker Desktop.
2. Írd be a PowerShellbe:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull a PowerShellben.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Az image nagy. Ha a letöltés kész, a PowerShell ezt írja ki:
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Az image letöltődött.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "A `docker pull` `error during connect` hibával leáll"
    Egy ilyen hiba:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    azt jelenti, hogy nem fut a Docker-motor. Indítsd el a Docker Desktopot, várd meg, amíg a motor
    elindul, és próbáld újra.

!!! update "A videó felvétele óta"
    Elérhető egy ROS2 Jazzy image is, a `kaiaai/kaiaai:jazzy`. Ez a könyv az Iron image-et
    (`kaiaai/kaiaai:iron`) használja.

A szoftverek telepítve vannak. Következik a firmware feltöltése és a robot üzembe helyezése.
