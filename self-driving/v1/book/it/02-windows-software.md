# 2. Installa il software su un PC Windows

Video (in inglese): [Step by Step Arduino Self-Driving Robot software setup](https://youtu.be/IOQBNl0O_tI)
{: .video-link }

Questo capitolo ha due parti. Prima installi l'Arduino IDE con la toolchain ESP32 e il firmware del
robot, e verifichi che il firmware si compili. Poi installi la parte del PC che controlla il robot:
ROS2 gira su Linux, quindi aggiungi WSL2, Docker Desktop, un server X (per vedere i programmi Linux
con interfaccia grafica) e PowerShell, poi scarichi l'immagine del software del robot.

Ti serve un PC con Windows 10 (o successivo), almeno 8 GB di RAM e una connessione a internet, ma
non il robot. Aspettati download pesanti e un paio di riavvii.

!!! note
    Su Ubuntu Linux, passa invece al capitolo 8. Solo per la simulazione (capitolo 6), salta la
    parte su Arduino: installa WSL2, Docker Desktop, il server X e PowerShell, e scarica l'immagine
    Docker.

!!! tip "Quale Arduino IDE?"
    Funzionano sia l'Arduino IDE 2.x sia l'1.8.19. Ti consiglio l'**1.8.19**: è collaudato e
    congelato, quindi non cambia sotto i tuoi piedi, mentre la 2.x mi ha dato qualche grattacapo.
    Questo capitolo tratta prima la 2.x, poi la [1.8.19](#if-you-prefer-arduino-ide-1-8-19).

## Installa l'Arduino IDE 2

1. Su arduino.cc, apri **Software** e sotto **Arduino IDE 2.x** scarica la prima opzione
   **Windows** (Win 10 e successivi, 64 bit). Nel video è stato usato l'Arduino IDE 2.3.4.
   ![Opzioni di download dell'Arduino IDE 2.](yt:IOQBNl0O_tI@0:28#crop=0,0,0.94,0.86)
2. Esegui il programma di installazione, accetta le impostazioni predefinite e avvia l'IDE. Se
   Windows Firewall lo chiede, fai clic su **Allow** (Consenti).

## Aggiungi la toolchain ESP32 di Espressif

Il cervello del robot è un ESP32, quindi l'IDE ha bisogno del compilatore e dell'SDK ESP32 di
Espressif.

1. Vai su **File → Preferences**. In **Additional boards manager URLs**, incolla questo URL e fai
   clic su **OK**:

    ```
    https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
    ```

    ![File → Preferences: incolla l'URL di Espressif e fai clic su OK.](frames/open_file_preferences_in_arduino_2_paste_espressive_toolchain_url_and_click_ok.jpg#crop=0.19,0.26,0.68,0.72)
2. Vai su **Tools → Board → Boards Manager**.
3. Cerca `Espressif`. Per **esp32 by Espressif Systems**, seleziona la versione **2.0.17**, non la
   più recente, e fai clic su **INSTALL**. Poi chiudi l'IDE.
   ![Seleziona la versione 2.0.17.](yt:IOQBNl0O_tI@1:16#crop=0.19,0.25,0.3,0.44)

!!! update "Dopo la registrazione del video"
    Resta sul pacchetto delle schede ESP32 **2.0.17**:

    - Non la **2.0.15**: la sua HardwareSerial è difettosa, quindi il firmware si compila ma il
      LiDAR non restituisce dati. Dalla 2.0.16 in poi funziona; si consiglia la 2.0.17.
    - Non la **3.x**: ha rimosso `ledcAttachPin`/`ledcSetup`, che il firmware usa.

## Scarica il progetto del firmware del robot {: #download-the-robot-firmware-project }

1. Vai su [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware) e fai clic su
   **Releases**.
   ![Il repository kaiaai/firmware; Releases è a destra.](yt:IOQBNl0O_tI@1:34)
2. Nell'ultima release, espandi **Assets** e scarica **Source code (zip)**.
   ![Scarica Source code (zip).](yt:IOQBNl0O_tI@1:38)
3. Apri lo ZIP (`firmware-0.8.6.zip` al momento in cui scrivo) ed entra nella sua cartella
   `firmware-*`. Contiene `.arduinoIDE`, `kaiaai-esp32`, `libraries`, `tools` e alcuni file.
   ![Dentro la cartella firmware-*.](frames/inside_the_firmware_folder.jpg#crop=0.34,0.32,0.66,0.66)
4. Copia **tutto** il contenuto di quella cartella nella cartella degli sketch di Arduino, di solito
   `Documents\Arduino`. Così installi il progetto del firmware e le versioni collaudate delle
   librerie che gli servono.
   ![Copia tutto nella cartella degli sketch.](frames/copy_everything_into_your_sketch_folder.jpg#crop=0,0.31,1,0.68)

!!! tip
    La cartella degli sketch è indicata come **Sketchbook location** in **File → Preferences**. Con
    OneDrive, può trovarsi dentro OneDrive, come nel video.

## Installa il plugin dell'Arduino IDE

Il plugin `arduino-spiffs-upload` carica più avanti i file di configurazione del robot sull'ESP32.

1. Nello ZIP, entra in `.arduinoIDE`, poi in `plugins`.
2. Copia tutto il contenuto nella cartella dei plugin dell'Arduino IDE, creandola se serve:

    ```
    C:\Users\YourUserName\.arduinoIDE\plugins\
    ```

    Sostituisci `YourUserName` con il tuo nome utente di Windows.

    ![Copia arduino-spiffs-upload-1.1.5.vsix nella cartella .arduinoIDE\plugins.](frames/copy_arduino-spiffs-upload_into_your_plugins_folder.jpg#crop=0,0.32,1,0.68)

## Compila il firmware

1. Avvia l'Arduino IDE. Se propone aggiornamenti di librerie o schede, fai clic su **LATER**. Le
   versioni più recenti possono impedire la compilazione.
   ![Fai clic su LATER alle proposte di aggiornamento.](yt:IOQBNl0O_tI@2:20)
2. Vai su **File → Open** e apri lo sketch `kaiaai-esp32` dalla cartella degli sketch.
3. Fai clic sul selettore della scheda, scegli **Select other board and port**, cerca `doit`,
   seleziona **DOIT ESP32 DEVKIT V1** e fai clic su **OK**. Per compilare non serve una porta.
   ![Seleziona DOIT ESP32 DEVKIT V1.](frames/select_doit_esp32_devkit_v1.jpg#crop=0.18,0.18,0.68,0.70)
4. Fai clic su **Verify** (il segno di spunta). La compilazione può richiedere qualche minuto e
   dovrebbe terminare senza errori, con un riepilogo della memoria.
   ![Il firmware compilato.](frames/the_firmware_compiled.jpg#crop=0.18,0.18,0.68,0.81)

!!! update "Dopo la registrazione del video"
    Il Library Manager dell'Arduino IDE 2.x può sostituire di nascosto le librerie incluse
    `MotorController` e `PID` con librerie omonime di altri autori, causando errori come
    `use of deleted function MotorController()` o `ledcAttachPin was not declared`. Per evitarlo,
    rinomina le librerie kaiaai in `Documents\Arduino\libraries` (per esempio in
    `MotorController_kaia`).

!!! tip "Errore di compilazione: `#error This code runs on ESP32`"
    Non è selezionata nessuna scheda ESP32. Selezionala come al passo 3. Se non compare nessuna
    scheda ESP32, aggiungi prima la toolchain di Espressif.

## Se preferisci l'Arduino IDE 1.8.19 {: #if-you-prefer-arduino-ide-1-8-19 }

Usalo al posto dell'IDE 2; altrimenti passa a [Installa WSL2 di Windows](#install-windows-wsl2).

1. Nella pagina **Software** di arduino.cc, sotto **Legacy IDE (1.8.X)**, scarica
   **Arduino IDE 1.8.19** per Windows (Win 7 e successivi). Installalo e avvialo.
   ![L'Arduino IDE 1.8.19 nella sezione Legacy IDE.](yt:IOQBNl0O_tI@2:56)
2. In **File → Preferences**, incolla lo stesso URL di Espressif in **Additional Boards Manager
   URLs**. In **Tools → Board → Boards Manager**, cerca `esp32`, seleziona la versione **2.0.17** di
   **esp32 by Espressif Systems** e fai clic su **Install**.

<div class="pair" markdown="1">
![File → Preferences nell'IDE 1.8.19.](frames/file_preferences_old_ide.jpg#crop=0.28,0.21,0.44,0.55)
![Boards Manager: esp32 2.0.17.](frames/boards_manager_select_2_0_17.jpg#crop=0.23,0.21,0.54,0.56)
</div>

3. Copia il progetto del firmware in `Documents\Arduino` come in
   [Scarica il progetto del firmware del robot](#download-the-robot-firmware-project). Con l'IDE
   1.8.19, la cartella `tools` copiata aggiunge **Tools → ESP32 Sketch Data Upload**; salta il
   passaggio del plugin.
4. Vai su **File → Open** e apri `Documents\Arduino\kaiaai-esp32`.
5. Vai su **Tools → Board → ESP32 Arduino** e seleziona **ESP32 Dev Module**.
   ![Seleziona ESP32 Dev Module.](frames/select_esp32_dev_module.jpg#crop=0,0,0.52,0.62)
6. Fai clic su **Verify**. Può richiedere qualche minuto e dovrebbe terminare senza errori.
   ![Compilazione nell'Arduino IDE 1.8.19.](yt:IOQBNl0O_tI@4:16)

## Installa WSL2 di Windows {: #install-windows-wsl2 }

ROS2, il software che controlla il robot, gira su Linux. WSL2 (Windows Subsystem for Linux) fa
girare Linux sul tuo PC Windows.

1. Fai clic su **Start**, digita `cmd` e su **Command Prompt** (Prompt dei comandi) scegli
   **Run as administrator** (Esegui come amministratore).
   ![Esegui il Prompt dei comandi come amministratore.](frames/run_command_prompt_as_administrator.jpg#crop=0,0.1,0.52,0.86)
2. Esegui questo comando e attendi che segnali il successo:

    ```
    wsl --install --no-distribution
    ```

    ![WSL2 installato; riavvia per completare.](yt:IOQBNl0O_tI@4:37#crop=0.12,0.2,0.58,0.42)
3. Riavvia il PC.

!!! update "Dopo la registrazione del video"
    Se l'installazione di WSL2 non riesce, segui le istruzioni di Microsoft per l'installazione e la
    risoluzione dei problemi di WSL su learn.microsoft.com. Come ultima risorsa, esegui Ubuntu in
    una macchina virtuale (appendice A), anche se secondo la mia esperienza rende ROS2 lento.

## Installa Docker Desktop

Docker installa ed esegue in un colpo solo una grande raccolta di software per la robotica.

1. Vai su docs.docker.com/desktop/install/windows-install/ e scarica
   **Docker Desktop for Windows - x86_64** (per un tipico PC Intel o AMD).
   ![Scarica il programma di installazione x86_64.](yt:IOQBNl0O_tI@4:54)
2. Esegui `Docker Desktop Installer.exe`, lascia selezionato **Add shortcut to desktop** e fai clic
   su **OK**.
3. Alla schermata **Installation succeeded**, fai clic su **Close and restart**.
   ![Fai clic su Close and restart.](frames/click_close_and_restart.jpg#crop=0.11,0.2,0.481,0.59)

!!! note
    Docker Desktop è gratuito per uso personale; l'uso commerciale nelle aziende più grandi richiede
    un abbonamento a pagamento.

## Installa il server X

Il server X mostra sul desktop di Windows l'interfaccia grafica del software Linux del robot, come la
vista della mappa. Il video usa VcXsrv.

1. Vai su [sourceforge.net/projects/vcxsrv/](https://sourceforge.net/projects/vcxsrv/) e fai clic su
   **Download**.
   ![Scarica VcXsrv da SourceForge.](yt:IOQBNl0O_tI@5:34)
2. Esegui il programma di installazione `vcxsrv` con i componenti e la cartella predefiniti.

## Avvia Docker Desktop e il server X

1. Avvia **Docker Desktop** dalla sua icona sul desktop. Non serve un account: fai clic su **Skip**
   nella schermata di accesso e nel sondaggio. Quando il Docker Engine è partito, chiudi la
   finestra; il motore continua a girare.

![Avvio del Docker Engine.](yt:IOQBNl0O_tI@6:04#crop=0.08,0.08,0.84,0.84)

2. Avvia **XLaunch** dal desktop. In **Display settings**, imposta **Display number** a `0`
   (zero), lascia **Multiple windows** e fai clic su **Next**. Accetta le altre impostazioni
   predefinite e fai clic su **Finish**.
   ![Imposta Display number a 0.](frames/set_display_to_zero.jpg#crop=0.03,0.05,0.34,0.47)

!!! tip
    Avvia il server X dopo ogni riavvio del PC, prima di aprire qualsiasi interfaccia grafica del
    robot. Se RViz o un'altra interfaccia grafica di ROS2 segnala `could not connect to display`, il
    server X non è in esecuzione.

## Installa PowerShell

Digiterai i comandi Docker del robot in PowerShell.

1. Vai su [github.com/PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) e fai clic su
   **Releases**.
   ![Apri le release di PowerShell.](yt:IOQBNl0O_tI@6:22)
2. Negli **Assets** dell'ultima release, scarica `PowerShell-<version>-win-x64.exe` (nel video,
   `PowerShell-7.5.0-win-x64.exe`).
   ![Scarica l'asset win-x64.exe.](frames/download_the_win_x64_exe_asset.jpg#crop=0,0,0.94,1)
3. Esegui il programma di installazione.
4. Fai clic su **Start**, digita `powershell` e avvia **PowerShell 7 (x64)**. Aggiungilo alla barra
   delle applicazioni.
   ![PowerShell 7 (x64), non il vecchio Windows PowerShell.](frames/run_powershell_7.jpg#crop=0,0.08,0.52,0.78)

## Scarica l'immagine del software del robot

1. Assicurati che Docker Desktop sia in esecuzione.
2. In PowerShell, digita:

    ```
    docker pull kaiaai/kaiaai:iron
    ```

    ![docker pull in PowerShell.](frames/docker_pull.jpg#crop=0.05,0.09,0.71,0.3)
3. L'immagine è grande. Al termine, PowerShell mostra
   `Status: Downloaded newer image for kaiaai/kaiaai:iron`.
   ![L'immagine è stata scaricata.](yt:IOQBNl0O_tI@6:51#crop=0.04,0.08,0.73,0.67)

!!! warning "`docker pull` non riesce con `error during connect`"
    Un errore come questo:

    ```
    error during connect: Post "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/...": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
    ```

    significa che il Docker Engine non è in esecuzione. Avvia Docker Desktop, attendi che il motore
    parta e riprova.

!!! update "Dopo la registrazione del video"
    È disponibile anche un'immagine ROS2 Jazzy, `kaiaai/kaiaai:jazzy`. Questo libro usa l'immagine
    Iron, `kaiaai/kaiaai:iron`.

Il software è installato. Ora caricherai il firmware e metterai in funzione il robot.
