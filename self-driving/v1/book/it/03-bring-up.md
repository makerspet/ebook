# 3. Carica il firmware e metti in funzione il robot

Video (in inglese): [Step by Step Arduino LiDAR Robot Bringup](https://youtu.be/tKfVU1n5TjA)
{: .video-link }

Carichi sull'ESP32 il firmware e la sua configurazione (i "dati dello sketch"), colleghi il robot al
tuo WiFi e avvii il software ROS2 sul PC. Alla fine fai girare le ruote dalla tastiera e vedi i dati
del LiDAR in tempo reale.

Ti servono il robot montato (capitolo 1) e il software sul PC del capitolo 2. Calcola circa
30 minuti.

## Carica il firmware

Questi passaggi usano l'Arduino IDE 2.x. Con l'IDE 1.8.19, vedi
[Se usi l'Arduino IDE 1.8.19](#ide1-upload) più avanti; cambiano solo i menu.

1. Apri lo sketch `kaiaai-esp32`. Se l'IDE propone aggiornamenti di librerie o schede, fai clic su **LATER**.

   ![Chiudi i pop-up di aggiornamento. Non aggiornare.](frames/close_the_update_pop_ups_don_not_update_libraries_boards.jpg#crop=0.18,0.04,0.68,0.96)

2. Collega l'ESP32 al PC via USB, con l'interruttore di accensione della scheda su **off**.

   ![Collega il cavo USB all'ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Nel selettore della scheda, scegli **DOIT ESP32 DEVKIT V1** e la tua porta COM (`COM3` nel video).

   ![Seleziona la scheda e la porta COM.](frames/select_the_board_and_com_port.jpg#crop=0.28,0.23,0.48,0.6)

4. Fai clic su **Upload** (la freccia verso destra). La prima compilazione richiede un po' di tempo.
5. Quando l'output mostra `Connecting....`, tieni premuto **BOOT** per 3–5 secondi per mettere
   l'ESP32 in modalità download.

   <div class="pair" markdown="1">
   ![Il caricamento inizia a connettersi…](frames/hold_boot_when_the_upload_starts_connecting.jpg#crop=0.18,0.04,0.68,0.96)
   ![…ora premi BOOT per 3–5 secondi.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

!!! update "Dopo la registrazione del video"
    Con alcune schede ESP32 non serve premere BOOT; se il caricamento riesce senza, va bene. Se non
    riesce con `Failed to connect to ESP32: No serial data received`, riprova e premi BOOT non appena
    compare `Connecting...`.

6. Verifica che il caricamento sia riuscito: l'output termina con `Hash of data verified.` e
   `Hard resetting via RTS pin...`.

   ![Firmware caricato correttamente.](frames/firmware_upload_success.jpg#crop=0.09,0.04,0.82,0.96)

7. Apri **Tools → Serial Monitor** a **115200 baud** e premi il pulsante **EN** (reset) dell'ESP32.

   ![Premi il pulsante di reset (EN) dell'ESP32.](frames/press_esp32_reset.jpg)

8. L'ESP32 si avvia e chiede i dati dello sketch, come previsto:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

   ![L'ESP32 chiede i dati dello sketch.](yt:tKfVU1n5TjA@1:27#crop=0.36,0.40,0.50,0.47)

## Carica i dati dello sketch

I dati dello sketch sono il file di configurazione del robot, `config.yaml`, più la pagina web per
configurare il WiFi. Stanno in un'area separata della flash (SPIFFS), quindi si caricano a parte.

1. **Chiudi il Serial Monitor**: tiene occupata la porta COM e il caricamento non riuscirebbe.
2. Apri **Sketch → Show Sketch Folder** ed entra nella cartella `data`. Contiene `config.yaml`, che
   il firmware carica all'accensione, file di configurazione per altro hardware, `favicon.png` e
   `index.html`.

   ![La cartella data.](yt:tKfVU1n5TjA@1:38#crop=0.1,0.37,0.68,0.5)

3. Elimina tutti i file `.yaml` **tranne** `config_mini_bdc_30p.yaml`, la configurazione per il
   BLD-120MM-PACK con la scheda BDC-30P. Lascia `favicon.png` e `index.html`.
4. Rinomina `config_mini_bdc_30p.yaml` in `config.yaml`. Imposta i pin dell'ESP32, i motori e il modello di LiDAR.

   <div class="pair" markdown="1">
   ![Lascia solo la configurazione della BDC-30P…](yt:tKfVU1n5TjA@1:44)
   ![…e rinominala in config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)
   </div>


5. Fai clic nella finestra del codice, premi **Ctrl+Shift+P**, digita `Upload` e fai clic su
   **Upload SPIFFS to Pico/ESP8266/ESP32**. A `Connecting....`, tieni premuto **BOOT** per 3–5 secondi.

   ![Scegli Upload SPIFFS to Pico/ESP8266/ESP32.](frames/pick_upload_spiffs.jpg#crop=0.18,0.04,0.68,0.96)

   Verifica che il caricamento sia riuscito: l'IDE mostra **SPIFFS upload completed!**

   ![Caricamento dei dati dello sketch completato.](frames/completed_spiffs_upload_successfully.jpg#crop=0.18,0.04,0.68,0.96)

6. Se non riesce subito con `ERROR: No port specified, check IDE menus.`, riavvia l'IDE e riprova.
   Succede spesso.

   ![Un errore comune nel caricamento SPIFFS.](yt:tKfVU1n5TjA@1:56#crop=0.36,0.40,0.50,0.16)

!!! tip "Se il caricamento dei dati dello sketch continua a non riuscire"
    - `Could not open COM3, the port doesn't exist`: chiudi il Serial Monitor, controlla il cavo
      USB, riprova.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: un nome di file in `data` supera
      i 30 caratteri.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: nell'IDE è selezionata la scheda
      sbagliata.

    Altre soluzioni nell'appendice B.

7. Chiudi la scheda di output SPIFFS Upload, riapri il Serial Monitor e premi **EN**. L'ESP32
   carica `config.yaml` ed entra in modalità di configurazione WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![Configurazione caricata; pronto per la configurazione WiFi.](yt:tKfVU1n5TjA@2:34#crop=0.36,0.40,0.50,0.47)

<div class="page-break"></div>

## Se usi l'Arduino IDE 1.8.19 {: #ide1-upload }

Salta questa sezione se usi l'IDE 2.x. Con l'IDE 1.8.19, segui questi passaggi al posto delle due
sezioni precedenti.

### Carica il firmware

1. Apri lo sketch `kaiaai-esp32`. Se l'IDE propone aggiornamenti di librerie o schede, rifiutali.
2. Collega l'ESP32 al PC via USB, con l'interruttore di accensione della scheda su **off**.

   ![Collega il cavo USB all'ESP32.](frames/plug_the_usb_cable_into_the_esp32.jpg)

3. Seleziona **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Scegli ESP32 Dev Module.](frames/select_tools_board_esp32_arduino_esp32_dev_module.jpg#crop=0.23,0,0.63,0.8)

4. Seleziona la tua porta COM in **Tools → Port**.
5. Fai clic su **Upload** (la freccia verso destra). La prima compilazione richiede un po' di tempo.
6. Quando l'output mostra `Connecting....`, tieni premuto **BOOT** per 3–5 secondi.

   ![Ora premi BOOT per 3–5 secondi.](frames/press_boot_for_3_5_seconds_now.jpg)

!!! update "Dopo la registrazione del video"
    Con alcune schede ESP32 non serve premere BOOT; se il caricamento riesce senza, va bene. Se non
    riesce con `Failed to connect to ESP32: No serial data received`, riprova e premi BOOT non appena
    compare `Connecting...`.

7. Attendi la fine del caricamento e verifica che sia riuscito: l'output termina con
   `Hash of data verified.` e `Hard resetting via RTS pin...`.

   ![Caricamento del firmware nell'IDE 1.8.19.](frames/uploading_the_firmware_ide1.jpg#crop=0.23,0,0.54,1)

8. Apri **Tools → Serial Monitor** e imposta il baud rate a **115200**.
9. Premi il pulsante **EN** (reset) dell'ESP32.

   ![Premi il pulsante di reset (EN) dell'ESP32.](frames/press_esp32_reset.jpg)

10. Verifica che l'ESP32 avvii il nuovo firmware e chieda i dati dello sketch:

    ```
    Kaia.ai firmware version 0.8.0-iron
    ESP IDF version v4.4.7-dirty
    SPIFFS mounted successfully
    Sketch data not found. Please upload sketch data.
    ```

    ![L'ESP32 avvia il nuovo firmware.](frames/serial_monitor_esp32_boots.jpg#crop=0,0,0.53,0.43)

### Carica i dati dello sketch

1. **Chiudi il Serial Monitor.** Finché è aperto, tiene occupata la porta COM e il caricamento dei
   dati dello sketch non riesce.
2. Apri **Sketch → Show Sketch Folder** ed entra nella cartella `data`.
3. Elimina tutti i file `.yaml` **tranne** `config_mini_bdc_30p.yaml`. Lascia `favicon.png` e
   `index.html`.
4. Rinomina `config_mini_bdc_30p.yaml` in `config.yaml`.

   ![Rinominalo in config.yaml.](frames/the_data_folder_rename_config_mini_bdc_30p_yaml_to_config_yaml.jpg#crop=0.09,0.33,0.70,0.52)


5. Esegui **Tools → ESP32 Sketch Data Upload**.

   ![Tools → ESP32 Sketch Data Upload.](yt:tKfVU1n5TjA@3:33#crop=0.23,0,0.4,0.67)

6. Quando l'output mostra `Connecting....`, tieni premuto **BOOT** per 3–5 secondi.

   <div class="pair" markdown="1">
   ![L'output mostra Connecting….](frames/sketch_data_upload_connecting_ide1.jpg#crop=0.23,0.04,0.54,0.96)
   ![…ora premi BOOT per 3–5 secondi.](frames/press_boot_for_3_5_seconds_now.jpg)
   </div>

7. Verifica che il caricamento sia riuscito: la barra di stato mostra **SPIFFS Image Uploaded** e
   l'output termina con `Hash of data verified.` e `Hard resetting via RTS pin...`.

   ![Caricamento dei dati dello sketch riuscito.](frames/sketch_data_upload_success_ide1.jpg#crop=0.23,0.04,0.54,0.96)

!!! tip "Se il caricamento dei dati dello sketch non riesce"
    - `Could not open COM3, the port doesn't exist`: chiudi il Serial Monitor, controlla il cavo
      USB, riprova.
    - `SPIFFS_write error(-10010): unknown` / `error adding file!`: un nome di file in `data` supera
      i 30 caratteri.
    - `This chip is ESP32-S3 not ESP32. Wrong --chip argument?`: nell'IDE è selezionata la scheda
      sbagliata.

    Altre soluzioni nell'appendice B.

8. Riapri **Tools → Serial Monitor**.
9. Premi il pulsante **EN** (reset) dell'ESP32.
10. Verifica che l'ESP32 carichi `config.yaml` ed entri in modalità di configurazione WiFi:

    ```
    SPIFFS mounted successfully
    /config.yaml found; loaded OK
    WiFi SSID unknown
    dest_ip unknown
    To enter web config push-and-release EN, then push-and-hold BOOT within 1 sec
    Setting up WiFi KAIA.AI; browse to http://192.168.4.1
    ```

    ![L'ESP32 si avvia e carica config.yaml.](frames/the_esp32_boots_and_loads_config_yaml.jpg#crop=0,0,0.53,0.86)

## Configura il WiFi del robot

In modalità di configurazione (modalità AP) l'ESP32 crea un proprio hotspot, `KAIA.AI`. Collegati a
esso e usa una pagina web per dare al robot il nome e la password del tuo WiFi e l'indirizzo IP del
PC su cui gira il software ROS2.

1. In modalità AP il LED di attività blu dell'ESP32 è **acceso fisso**.

   ![LED di attività acceso fisso: modalità AP.](yt:tKfVU1n5TjA@4:04)

   | LED di attività | Che cosa sta facendo il robot |
   |---|---|
   | Acceso fisso | Modalità AP, in attesa della configurazione WiFi |
   | Lampeggio lento, una volta al secondo | Connessione al tuo WiFi |
   | Lampeggio molto lento, una volta ogni 20 secondi | Connesso al WiFi, connessione al PC con ROS2 |
   | Lampeggio veloce | Connesso al PC con ROS2 |

2. Sul PC, in PowerShell o `cmd.exe`, esegui:

    ```
    ipconfig
    ```

3. Annota l'**IPv4 Address** sotto **Wireless LAN adapter Wi-Fi** (`192.168.1.113` nel video), non
   quello di un adattatore VMware o di un altro adattatore virtuale.

   ![Annota l'IPv4 Address dell'adattatore Wi-Fi.](yt:tKfVU1n5TjA@4:22#crop=0.08,0.15,0.72,0.66)

4. Collega il PC alla rete aperta **KAIA.AI**.

   ![Collegati a KAIA.AI.](yt:tKfVU1n5TjA@4:34)

5. Vai su `http://192.168.4.1` per aprire il **Kaia.ai Robot Configurator**.

   ![Il Kaia.ai Robot Configurator.](yt:tKfVU1n5TjA@4:50#crop=0,0,0.95,0.5)

6. Inserisci il nome del tuo WiFi in **SSID 2.4GHz** e la sua password in **WiFi Password**.
7. Inserisci l'indirizzo IPv4 del PC del passo 3 in **Local PC IPv4** e fai clic su **Connect**.

   ![Compila WiFi e IP del PC, poi fai clic su Connect.](yt:tKfVU1n5TjA@5:06)

!!! warning "Solo WiFi a 2.4 GHz"
    L'ESP32 non può usare i 5 GHz. Se il router ha nomi di rete separati, inserisci quello a 2.4 GHz
    (`NETGEAR48`, non `NETGEAR48_5G`, nel video).

8. La pagina mostra **Connecting to WiFi...** con le impostazioni salvate (`dest_port 8888` è la
   porta che il robot usa per raggiungere il PC). Il robot le salva in `/network.yaml`, si riavvia e
   si collega al tuo WiFi:

    ```
    /network.yaml found; loaded OK
    /config.yaml found; loaded OK
    Board model MINI-BDC30P-BODY with BDC-30P, version v1.1.1, manufacturer makerspet.com
    LIDAR model LDROBOT LD14P
    Motor driver type IN1_IN2; motor encoder type AB_QUAD
    Connecting to WiFi NETGEAR48 ... connected, IP 192.168.93.127
    ```

   ![Il robot si è riavviato e si è collegato al tuo WiFi.](frames/the_robot_restarted_and_joined_your_wifi.jpg#crop=0.18,0.125,0.82,0.875)

9. Assicurati che il PC si sia ricollegato al tuo WiFi prima di proseguire.

!!! note "Se l'indirizzo IP del PC cambia"
    Per esempio dopo un riavvio del router, il robot si collega al WiFi ma non trova il PC.
    Reimposta le impostazioni WiFi del robot (alla fine di questo capitolo) e inserisci il nuovo
    indirizzo.

## Avvia il software del robot sul PC

1. Assicurati che Docker Desktop sia in esecuzione.

   ![Docker Desktop deve essere in esecuzione.](yt:tKfVU1n5TjA@5:30)

2. Assicurati che il server X sia in esecuzione: mostra sul desktop le finestre del software del
   robot (RViz). Nel video è VcXsrv, avviato con XLaunch: imposta **Display number** a `0`, poi
   fai clic su **Next** fino a **Finish**.

   ![In XLaunch, imposta Display number a 0.](yt:tKfVU1n5TjA@5:37#crop=0.07,0.12,0.37,0.52)

3. Apri Windows PowerShell e avvia il container del software del robot:

    ```
    docker run --name makerspet -it --rm -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   ![Avvia il container kaiaai/kaiaai:iron.](yt:tKfVU1n5TjA@5:54)

   Il prompt diventa qualcosa come `root@6028bbee19de:/ros_ws#`: una shell Linux dentro il
   container. Il robot comunica con il PC sulla porta 8888/udp, da cui `dest_port 8888`.

!!! tip "Se docker run non riesce"
    - `error during connect: ... dockerDesktopLinuxEngine ...`: avvia Docker Desktop.
    - `Conflict. The container name "/makerspet" is already in use`: il container della sessione
      precedente è ancora in esecuzione. Esegui `docker container stop makerspet` e riprova. La
      prossima volta, esci da ogni shell con `exit` invece di chiudere la finestra.
    - `Ports are not available: exposing port TCP 0.0.0.0:4430`: riavvia il PC.

## Metti in funzione il robot e prova i motori

1. Apri il Serial Monitor di Arduino per seguire i messaggi del robot.
2. Metti il robot su un piedistallo, per esempio una scatoletta, così le ruote girano libere.

   ![Ruote sollevate.](yt:tKfVU1n5TjA@6:10)

3. Porta l'interruttore di accensione su **on** e premi **EN**. Il robot si collega al tuo WiFi e
   cerca di raggiungere il PC (`Connecting to Micro-ROS agent 192.168.1.113 ...`). Se il WiFi non si
   connette, premi di nuovo **EN**.
4. Nella shell del container, esegui:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![Avvia il launch del robot fisico.](yt:tKfVU1n5TjA@6:26)

5. Il robot si connette e il Serial Monitor stampa periodicamente lo stato:

    ```
    Connecting to Micro-ROS agent 192.168.1.113 ... success
    Syncing time ... OK
    micro-ROS client key 0x8B6C9A69; ROS2 node /pet
    Micro-ROS initialized
    LiDAR info Model: LDROBOT LD14P
    startLIDAR() result: OK
    Telem avg 24 max 27ms, LiDAR RPM 5.01, wheels RPM 0.00 0.00, battery 8.14V, RSSI -62dBm
    ```

   ![Il robot riporta il suo stato nel Serial Monitor.](frames/telem_robot_status.jpg)

6. Ora il LED di attività lampeggia rapidamente.

!!! tip "Leggi la riga di stato"
    `Telem` mostra la velocità del LiDAR, le velocità delle ruote, la tensione della batteria e il
    segnale WiFi (RSSI). **LiDAR RPM non deve essere zero.** Se resta a `0.00`, controlla i fili del
    LiDAR e che `config.yaml` corrisponda al tuo LiDAR (LD14P per impostazione predefinita).

!!! update "Dopo la registrazione del video: antivirus"
    L'antivirus può bloccare la connessione del robot al PC. Il mio Avast ha iniziato a bloccare
    queste porte a dicembre 2025. Se il robot si collega al WiFi ma non si connette mai al PC, prova
    a disattivare l'antivirus.

!!! tip "Connesso al WiFi, ma non al PC?"
    Se `Connecting to Micro-ROS agent ...` si ripete senza `success`:

    - Controlla che `physical.launch.py` sia in esecuzione nel container.
    - Controlla che il robot e il PC siano sulla stessa rete e che questa non impedisca ai
      dispositivi di comunicare tra loro ("isolamento dei client"), come fanno spesso le reti di
      bar, ristoranti e università.
    - Controlla che l'indirizzo IP del PC non sia cambiato.
    - Assicurati che il PC accetti le connessioni locali in ingresso e che l'antivirus non le
      blocchi (vedi il riquadro sopra).

    Altre soluzioni nell'appendice B.

7. In Windows Terminal, premi **Alt+Shift+-** per dividere orizzontalmente la finestra in un
   secondo riquadro PowerShell.
8. Fai clic al suo interno e apri un'altra shell nel container in esecuzione:

    ```
    docker exec -it makerspet bash
    ```

9. Avvia l'app di teleoperazione:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   ![Una seconda shell nel container esegue teleop_keyboard.](yt:tKfVU1n5TjA@6:54#crop=0.49,0.52,0.51,0.38)

!!! tip "Avanzato: cronologia dei comandi"
    In una shell del container, premi le frecce **su** e **giù** per scorrere i comandi più comuni
    del robot. Sono stati precaricati nella cronologia di bash quando è stata creata l'immagine
    Docker.

10. Con il riquadro della teleoperazione selezionato, fai girare le ruote:
    - Premi **w** più volte per accelerare in avanti fino al massimo. Osserva gli RPM delle ruote
      salire nel Serial Monitor.
    - Premi **x** più volte per rallentare e andare in retromarcia.
    - Premi **spazio** per fermarti, poi **d** per ruotare a destra.
    - Premi **spazio** per fermarti, poi **a** per ruotare a sinistra.
    - Premi **spazio** per fermarti.

    ![Le ruote alla massima velocità.](yt:tKfVU1n5TjA@7:12)

Se entrambe le ruote girano nel verso giusto, i motori funzionano. Se una ruota non gira, gira nel
verso sbagliato o va solo alla massima velocità, vedi l'appendice B.

## Controlla il LiDAR

1. Spegni il robot e scollega il cavo USB.
2. Rimonta il LiDAR sui distanziali del LiDAR con **viti M3 a testa bombata**.

   ![Rimonta il LiDAR.](yt:tKfVU1n5TjA@7:48)

3. Fai clic in un riquadro PowerShell e premi **Alt+Shift+-** per dividerlo. Se un riquadro si apre
   nel punto sbagliato, digita `exit` al suo interno e riprova.
4. Apri un'altra shell del container e avvia la visualizzazione del LiDAR:

    ```
    docker exec -it makerspet bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Una terza shell apre RViz.](yt:tKfVU1n5TjA@8:14)

   Si apre una finestra di RViz vuota.

5. Accendi il robot. I punti bianchi in RViz sono ciò che vede il LiDAR; la freccia rossa indica
   la direzione verso cui è rivolto il robot.

   ![Scansione del LiDAR in tempo reale in RViz.](yt:tKfVU1n5TjA@8:41)

!!! warning "RViz non si apre?"
    `could not connect to display host.docker.internal:0.0` significa che il server X non è in
    esecuzione. Avvialo (display number 0) ed esegui di nuovo il comando.

!!! note
    Qualche riga `message(s) lost` e `RESULT_CRC_ERROR` ogni tanto è normale via WiFi. Per renderle
    rare, dai al robot un segnale WiFi forte e tieni la rete tranquilla mentre il robot è in
    funzione: per esempio, non guardare video in streaming su un altro PC o telefono collegato allo
    stesso WiFi.

## Spegni tutto

1. Spegni il robot.
2. Premi **Ctrl+C** in ogni shell.
3. Digita `exit` in ogni shell. Uscire dalla shell di `docker run` ferma il container, e `--rm` lo
   rimuove, così il nome è libero la volta successiva.

Ora mapperai casa tua e farai muovere il robot da solo aggirando gli ostacoli.

## Reimposta le impostazioni WiFi del robot

Per cambiare la rete WiFi o l'indirizzo IP del PC:

1. Alimenta l'ESP32 (via USB o a batteria).
2. Premi **EN**, poi entro 1 secondo tieni premuto **BOOT**. Il LED lampeggia molto velocemente.
3. Continua a tenerlo premuto finché il LED non resta acceso fisso.
4. Rilascia **BOOT**. L'ESP32 si riavvia in modalità AP; configura di nuovo il WiFi come sopra.

<div class="pair" markdown="1">
![Premi EN, poi tieni premuto BOOT.](yt:tKfVU1n5TjA@9:16)
![Rilascia BOOT: modalità di configurazione WiFi.](yt:tKfVU1n5TjA@9:24)
</div>

Documentazione completa e risoluzione dei problemi:
[makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/) e appendice B.
