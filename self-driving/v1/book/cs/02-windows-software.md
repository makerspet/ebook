# 2. Nainstalujte software na PC s Windows

Video (v angličtině): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Kapitola má dvě poloviny. Nejprve nainstalujete Arduino IDE s nástroji pro ESP32 a firmware robota
a ověříte, že se firmware zkompiluje. Potom nainstalujete software na PC, který robota ovládá: ROS2
běží na Linuxu, proto přidáte WSL2, Docker Desktop, X server (abyste viděli linuxové programy
s grafickým rozhraním) a PowerShell a nakonec stáhnete obraz se softwarem robota.

Potřebujete PC s Windows 10 (nebo novějšími) s alespoň 8 GB RAM a připojením k internetu, robota
zatím ne. Počítejte s velkými stahováními a několika restarty.

!!! note
    Na Ubuntu Linuxu místo toho přejděte rovnou ke kapitole 8. Pokud chcete jen simulaci (kapitola 6),
    část o Arduinu přeskočte: nainstalujte WSL2, Docker Desktop, X server a PowerShell a stáhněte
    obraz Dockeru.

!!! tip "Které Arduino IDE?"
    Fungují obě, Arduino IDE 2.x i 1.8.19. Doporučuji **1.8.19**: je osvědčené a zmrazené, takže se
    vám pod rukama nezmění, kdežto s 2.x jsem měl nějaké potíže. Kapitola popisuje nejprve 2.x,
    potom [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Nainstalujte Arduino IDE 2

1. Na arduino.cc otevřete **Software** a v části **Arduino IDE 2.x** stáhněte první možnost pro
   **Windows** (Win 10 and newer, 64 bits). Ve videu je Arduino IDE 2.3.4.
   ![Možnosti stažení Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Spusťte instalátor, ponechte výchozí volby a spusťte IDE. Pokud se zeptá Windows Firewall,
   klikněte na **Allow** (Povolit).

## Přidejte nástroje Espressif pro ESP32

Mozkem robota je ESP32, takže IDE potřebuje kompilátor a SDK pro ESP32 od firmy Espressif.

1. Otevřete **File → Preferences**. Do pole **Additional boards manager URLs** vložte tuto adresu
   URL a klikněte na **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: vložte adresu URL Espressif a klikněte na OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Otevřete **Tools → Board → Boards Manager**.
3. Vyhledejte `Espressif`. U balíčku **esp32 by Espressif Systems** vyberte verzi **2.0.17**, ne
   nejnovější, a klikněte na **INSTALL**. Pak IDE zavřete.
   ![Vyberte verzi 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Od natočení videa"
    Zůstaňte u balíčku desek ESP32 **2.0.17**:

    - Ne **2.0.15**: má rozbitý HardwareSerial, takže se firmware zkompiluje, ale LiDAR nevrací
      žádná data. Verze 2.0.16 a novější fungují; doporučená je 2.0.17.
    - Ne **3.x**: odstranila `ledcAttachPin`/`ledcSetup`, které firmware používá.

## Stáhněte projekt firmwaru robota {: #download-the-robot-firmware-project }

1. Otevřete [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) a klikněte na
   **Releases**.
   ![Repozitář kaiaai/firmware; Releases je vpravo.](yt:IOQBNl0O_tI@1:34)
2. V nejnovějším vydání rozbalte **Assets** a stáhněte **Source code (zip)**.
   ![Stáhněte Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Otevřete ZIP (v době psaní `firmware-0.8.6.zip`) a vstupte do jeho složky `firmware-*`.
   Obsahuje `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` a několik souborů.
   ![Uvnitř složky firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Zkopírujte **vše** z této složky do své složky se sketchi Arduina, obvykle
   `Documents\Arduino`. Tím nainstalujete projekt firmwaru i otestované verze knihoven, které
   potřebuje.
   ![Zkopírujte vše do složky se sketchi.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    Složku se sketchi najdete jako **Sketchbook location** v **File → Preferences**. S OneDrive
    může být uvnitř OneDrive, jako ve videu.

## Nainstalujte plugin pro Arduino IDE

Plugin `arduino-spiffs-upload` později nahraje do ESP32 konfigurační soubory robota.

1. V ZIPu přejděte do `.arduinoIDE` a pak do `plugins`.
2. Zkopírujte vše, co obsahuje, do složky pluginů Arduino IDE (pokud neexistuje, vytvořte ji):

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    `YourUserName` nahraďte svým uživatelským jménem ve Windows.

    ![Zkopírujte arduino-spiffs-upload-1.1.5.vsix do složky .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Zkompilujte firmware

1. Spusťte Arduino IDE. Pokud nabídne aktualizace knihoven nebo desek, klikněte na **LATER**.
   Novější verze mohou kompilaci rozbít.
   ![U nabídek aktualizací klikněte na LATER.](yt:IOQBNl0O_tI@2:20)
2. Otevřete **File → Open** a ve složce se sketchi otevřete sketch `kaiaai-esp32`.
3. Klikněte na výběr desky, zvolte **Select other board and port**, vyhledejte `doit`, vyberte
   **DOIT ESP32 DEVKIT V1** a klikněte na **OK**. Ke kompilaci port nepotřebujete.
   ![Vyberte DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Klikněte na **Verify** (fajfka). Kompilace může trvat několik minut a měla by skončit bez chyb
   s přehledem využití paměti.
   ![Firmware je zkompilovaný.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Od natočení videa"
    Library Manager v Arduino IDE 2.x může potichu nahradit přibalené knihovny `MotorController`
    a `PID` stejnojmennými knihovnami jiných autorů, což vede k chybám jako
    `use of deleted function MotorController()` nebo `ledcAttachPin was not declared`. Předejdete
    tomu přejmenováním knihoven kaiaai v `Documents\Arduino\libraries` (například na
    `MotorController_kaia`).

!!! tip "Chyba kompilace: `#error This code runs on ESP32`"
    Není vybraná žádná deska ESP32. Vyberte ji jako v kroku 3. Pokud v seznamu žádné desky ESP32
    nejsou, nejprve přidejte nástroje Espressif.

## Pokud dáváte přednost Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Tento postup použijte místo IDE 2; jinak přeskočte na [Nainstalujte WSL2 ve Windows](#install-windows-wsl2).

1. Na arduino.cc v části **Software** pod **Legacy IDE (1.8.X)** stáhněte **Arduino IDE 1.8.19**
   pro Windows (Win 7 and newer). Nainstalujte ho a spusťte.
   ![Arduino IDE 1.8.19 v části Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. V **File → Preferences** vložte stejnou adresu URL Espressif do pole **Additional Boards Manager URLs**.
   V **Tools → Board → Boards Manager** vyhledejte `esp32`, vyberte verzi **2.0.17** balíčku
   **esp32 by Espressif Systems** a klikněte na **Install**.

<div class="pair" markdown="1">
![File → Preferences v IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Zkopírujte projekt firmwaru do `Documents\Arduino` jako v části
   [Stáhněte projekt firmwaru robota](#download-the-robot-firmware-project). V IDE 1.8.19
   zkopírovaná složka `tools` přidá **Tools → ESP32 Sketch Data Upload**; krok s pluginem přeskočte.
4. Otevřete **File → Open** a otevřete `Documents\Arduino\kaiaai-esp32`.
5. Otevřete **Tools → Board → ESP32 Arduino** a vyberte **ESP32 Dev Module**.
   ![Vyberte ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Klikněte na **Verify**. Může to trvat několik minut a mělo by to skončit bez chyb.
   ![Kompilace v Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Nainstalujte WSL2 ve Windows {: #install-windows-wsl2 }

ROS2, software, který robota ovládá, běží na Linuxu. WSL2 (Windows Subsystem for Linux) spouští
Linux na vašem PC s Windows.

1. Klikněte na **Start**, napište `cmd` a u **Command Prompt** (Příkazový řádek) zvolte **Run as
   administrator** (Spustit jako správce).
   ![Spusťte Command Prompt jako správce.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Spusťte tento příkaz a počkejte, až ohlásí úspěch:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 je nainstalované; instalaci dokončíte restartem.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Restartujte PC.

!!! update "Od natočení videa"
    Pokud se WSL2 nepodaří nainstalovat, postupujte podle pokynů Microsoftu k instalaci WSL a řešení
    problémů na learn.microsoft.com. V krajním případě spusťte Ubuntu ve virtuálním počítači
    (příloha A), i když podle mých zkušeností pak ROS2 reaguje se zpožděním.

## Nainstalujte Docker Desktop

Docker najednou nainstaluje a spustí velkou sbírku softwaru pro robotiku.

1. Přejděte na docs.docker.com/desktop/install/windows-install/ a stáhněte
   **Docker Desktop for Windows - x86_64** (pro běžné PC s procesorem Intel nebo AMD).
   ![Stáhněte instalátor x86_64.](yt:IOQBNl0O_tI@4:54)
2. Spusťte `Docker Desktop Installer.exe`, nechte zaškrtnuté **Add shortcut to desktop** a klikněte
   na **OK**.
3. Po zprávě **Installation succeeded** klikněte na **Close and restart**.
   ![Klikněte na Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop je pro osobní použití zdarma; komerční použití ve větších firmách vyžaduje
    placené předplatné.

## Nainstalujte X server

X server zobrazuje grafické rozhraní linuxového softwaru robota, například zobrazení mapy, na vaší
ploše Windows. Ve videu je použit VcXsrv.

1. Otevřete [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) a klikněte
   na **Download**.
   ![Stáhněte VcXsrv ze SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Spusťte instalátor `vcxsrv` s výchozími součástmi a složkou.

## Spusťte Docker Desktop a X server

1. Spusťte **Docker Desktop** z ikony na ploše. Účet nepotřebujete: na přihlašovací obrazovce
   i u dotazníku klikněte na **Skip**. Jakmile se Docker Engine spustí, okno zavřete; engine
   poběží dál.

![Spouštění Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Spusťte z plochy **XLaunch**. Na stránce **Display settings** nastavte **Display number** na `0`
   (nulu), ponechte **Multiple windows** a klikněte na **Next**. Ostatní výchozí volby přijměte
   a klikněte na **Finish**.
   ![Nastavte Display number na 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    X server spouštějte po každém restartu PC, ještě před spuštěním jakéhokoli grafického programu
    robota. Pokud RViz nebo jiný grafický program ROS2 hlásí `could not connect to display`, X server
    neběží.

## Nainstalujte PowerShell

Příkazy Dockeru pro robota budete psát v PowerShellu.

1. Otevřete [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) a klikněte
   na **Releases**.
   ![Otevřete vydání PowerShellu.](yt:IOQBNl0O_tI@6:22)
2. V části **Assets** nejnovějšího vydání stáhněte `PowerShell-<version>-win-x64.exe` (ve videu
   `PowerShell-7.5.0-win-x64.exe`).
   ![Stáhněte soubor win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Spusťte instalátor.
4. Klikněte na **Start**, napište `powershell` a spusťte **PowerShell 7 (x64)**. Připněte ho na
   hlavní panel.
   ![PowerShell 7 (x64), ne starší Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Stáhněte obraz se softwarem robota

1. Zkontrolujte, že Docker Desktop běží.
2. V PowerShellu napište:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull v PowerShellu.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. Obraz je velký. Po dokončení PowerShell vypíše
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![Obraz je stažený.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` selže s chybou `error during connect`"
    Chyba jako tato:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    znamená, že engine Dockeru neběží. Spusťte Docker Desktop, počkejte na engine a zkuste to znovu.

!!! update "Od natočení videa"
    K dispozici je také obraz s ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Tato kniha používá obraz Iron,
    `kaiaai/kaiaai:iron`.

Software je nainstalovaný. Dále nahrajete firmware a oživíte robota.
