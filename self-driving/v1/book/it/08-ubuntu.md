# 8. Usa un PC con Ubuntu

Video (in inglese): [Arduino/ROS2 self driving robot - Ubuntu software setup and robot bring up](https://youtu.be/fHPyjVdTNg4)
{: .video-link }

Questo capitolo ripete i capitoli 2 e 3 su un PC con **Ubuntu 22.04**. Le differenze: dai al tuo
utente l'accesso alle porte seriali, installi due componenti Python che servono al caricatore
dell'ESP32, usi Docker Engine al posto di Docker Desktop e condividi il display X11 con il container
invece di far girare un server X. I passaggi uguali a Windows sono brevi e rimandano al capitolo 3.

Calcola circa un'ora, più il tempo per scaricare l'immagine Docker. Ti servono il robot montato, un
cavo USB per l'ESP32 e una rete WiFi a 2.4 GHz.

![Installazione del software e messa in funzione su Ubuntu 22.04.](yt:fHPyjVdTNg4@0:21)

## Installa l'Arduino IDE 1.8.19

1. Su arduino.cc, fai clic su **Software**, scorri fino a **Legacy IDE (1.8.X)** e scarica **Arduino IDE
   1.8.19** per **Linux 64 bits**. (**Just download** salta la donazione.)

   ![Scarica il Legacy IDE 1.8.19 per Linux a 64 bit.](yt:fHPyjVdTNg4@0:38)

2. Apri un terminale: fai clic sulla griglia **Apps**, digita `terminal`, fai clic destro sull'icona
   di Terminal e scegli **Add to Favorites** (aggiungi ai preferiti).
3. Estrai l'archivio (premi **Tab** per completare i nomi dei file):

    ```bash
    cd ~/Downloads
    ls
    tar -xvf arduino-1.8.19-linux64.tar.xz
    ```

   ![Estrazione dell'archivio di Arduino.](yt:fHPyjVdTNg4@1:18.5#crop=0.2,0.41,0.79,0.47)

4. Esegui lo script di installazione. Ti chiede la password perché installa a livello di sistema:

    ```bash
    cd arduino-1.8.19/
    sudo ./install.sh
    ```

   ![Lo script di installazione termina con "done!".](yt:fHPyjVdTNg4@2:39#crop=0.2,0.42,0.8,0.46)

5. In **Apps**, aggiungi **Arduino IDE** ai preferiti e avvialo.

## Aggiungi la toolchain dell'ESP32

Come nel capitolo 3.

1. In **File → Preferences**, incolla questo in **Additional Boards Manager URLs**:

    ```
    https://espressif.github.io/arduino-esp32/package_esp32_index.json
    ```

   ![Aggiunta dell'URL delle schede Espressif.](yt:fHPyjVdTNg4@1:58)

2. In **Tools → Board → Boards Manager**, imposta **Type** su **Contributed**, cerca **esp32 by
   Espressif Systems**, seleziona **2.0.17** e fai clic su **Install**.

   ![Installa esp32 versione 2.0.17.](yt:fHPyjVdTNg4@2:12)

3. Seleziona **Tools → Board → ESP32 Arduino → ESP32 Dev Module**.

   ![Scegli ESP32 Dev Module.](yt:fHPyjVdTNg4@2:25)

!!! update "Dopo la registrazione del video"
    Resta sul pacchetto delle schede ESP32 **2.0.17**. Nella 2.0.15 HardwareSerial non funziona: il
    firmware si compila ma il LiDAR non restituisce dati. La 3.x ha rimosso `ledcAttachPin`/`ledcSetup`,
    che servono al firmware.

## Datti l'accesso alle porte seriali e installa pyserial

Su Ubuntu solo i membri del gruppo `dialout` possono aprire le porte seriali, e il caricatore
dell'ESP32 (`esptool.py`) ha bisogno di due correzioni lato Python.

1. Aggiungi il tuo utente a `dialout` (nel video, `YOUR_USERNAME` è `ilia`):

    ```bash
    sudo usermod -a -G dialout YOUR_USERNAME
    ```

2. **Riavvia il PC** perché l'appartenenza al gruppo abbia effetto.

3. Installa pip e la libreria seriale di Python:

    ```bash
    sudo apt install -y python3-pip
    pip3 install pyserial
    ```

   ![pyserial installato.](yt:fHPyjVdTNg4@3:05#crop=0.28,0.35,0.66,0.47)

   Ignora l'avviso che `pyserial-miniterm` e `pyserial-ports` non sono nel PATH; l'Arduino IDE non
   li usa.

!!! tip "Il caricamento fallisce con \"No module named 'serial'\""
    Senza pyserial, il caricamento termina con `ModuleNotFoundError: No module named 'serial'` e
    `Error compiling for board ESP32 Dev Module.` Esegui i due comandi qui sopra e ricarica.

## Scarica il firmware e copialo nello sketchbook

1. Su [github.com/kaiaai/firmware](https://github.com/kaiaai/firmware), fai clic su **Releases**,
   espandi **Assets** sotto l'ultima release e scarica **Source code (tar.gz)**.

   ![Scarica l'ultima release del firmware.](yt:fHPyjVdTNg4@3:21)

2. Estrailo e copiane il contenuto nel tuo sketchbook, `~/Arduino`. Il video usa la release 0.8.4;
   usa il numero di versione del tuo file:

    ```bash
    cd ~/Downloads
    ls
    tar -xvf firmware-0.8.4.tar.gz
    cd firmware-0.8.4/
    cp -r * ~/Arduino/
    cd ~/Arduino/
    ls
    ```

   `ls` dovrebbe elencare `kaiaai-esp32` (lo sketch), `libraries`, `LICENSE`, `README.md` e `tools`.
   `tools` contiene il plugin **ESP32FS** per **ESP32 Sketch Data Upload**, quindi, a differenza di
   Windows, non devi installare un plugin SPIFFS a parte.

3. Gli strumenti di caricamento dell'ESP32 chiamano `python`, ma Ubuntu 22.04 ha solo `python3`.
   Crea un collegamento:

    ```bash
    sudo ln -s /usr/bin/python3 /usr/bin/python
    ```

   ![Firmware copiato e collegamento a python creato.](yt:fHPyjVdTNg4@3:57#crop=0.28,0.38,0.66,0.44)

!!! tip
    `ln: failed to create symbolic link '/usr/bin/python': File exists` significa che il collegamento
    c'è già (per esempio grazie a `python-is-python3`); salta questo passaggio.

## Carica il firmware

1. Riavvia l'Arduino IDE perché carichi le nuove librerie ed ESP32FS.
2. Apri `~/Arduino/kaiaai-esp32/kaiaai-esp32.ino` (**File → Open**).
3. **Prima** di collegare il robot, annota le porte in **Tools → Port**. Sul mio PC c'è solo
   `/dev/ttyS0`, una porta seriale integrata.

   ![Prima del collegamento compare solo /dev/ttyS0.](yt:fHPyjVdTNg4@4:23)

4. Collega l'ESP32 con l'interruttore di accensione del robot su **OFF**.
5. In **Tools → Port**, seleziona la nuova porta, di solito `/dev/ttyUSB0`.

   ![Seleziona /dev/ttyUSB0.](yt:fHPyjVdTNg4@4:39)

    !!! tip
        In alternativa esegui `ls /dev/ttyUSB*` prima e dopo il collegamento; la nuova voce è il tuo robot.

6. Fai clic su **Upload**. Quando l'output mostra `Connecting....`, tieni premuto **BOOT** per 3–5 secondi.

   ![Tieni premuto BOOT per 3–5 secondi mentre l'IDE si connette.](yt:fHPyjVdTNg4@4:50)

## Carica i dati di configurazione

La cartella `data` dello sketch contiene file YAML che descrivono i pin dell'ESP32 della scheda e le
caratteristiche del robot (base e diametro delle ruote, distanza tra le ruote, tipo di motore,
impulsi dell'encoder e altro).

1. Premi **Ctrl+K** (**Sketch → Show Sketch Folder**) e apri la cartella `data`.
2. Tieni il file YAML della tua scheda e del tuo robot ed elimina gli altri file `config*.yaml`. Per
   il BLD-120MM-PACK (corpo Mini, scheda BDC-30P), tieni `config_mini_bdc_30p.yaml`.

   ![Tieni config_mini_bdc_30p.yaml.](yt:fHPyjVdTNg4@5:12)

3. Rinominalo in `config.yaml`.

   ![Rinominalo in config.yaml.](yt:fHPyjVdTNg4@5:22)

4. Scollega l'ESP32 e ricollegalo.
5. Scegli **Tools → ESP32 Sketch Data Upload** e tieni premuto **BOOT** per 3–5 secondi mentre si connette.

   ![Tools → ESP32 Sketch Data Upload.](yt:fHPyjVdTNg4@5:41)

6. Al termine, scollega e ricollega l'ESP32.

!!! update "Il caricamento SPIFFS fallisce su Ubuntu"
    A volte il plugin SPIFFS di Ubuntu crea l'immagine (`[SPIFFS] upload : /tmp/.../kaiaai-esp32.spiffs.bin`)
    e poi stampa `SPIFFS Upload failed!` senza tentare il caricamento. In questo caso carica i dati
    una volta da un PC Windows (capitolo 3), poi continua a usare Ubuntu.

## Configura il WiFi del robot

1. Apri **Tools → Serial Monitor** (monitor seriale) a **115200** baud. Dovresti vedere la versione
   del firmware, `SPIFFS mounted successfully`, `/config.yaml found; loaded OK` e
   `Setting up WiFi KAIA.AI; browse to http://192.168.4.1`.
2. Copia l'indirizzo IP del tuo PC (nota la `I` maiuscola):

    ```bash
    hostname -I
    ```

   ![Configurazione WiFi pronta (in alto); l'indirizzo IP del PC (in basso).](yt:fHPyjVdTNg4@6:21)

    !!! note
        Se stampa più indirizzi (uno può essere di Docker), usa quello della tua rete di casa, per
        esempio `192.168.1.x`.

3. Collega il PC alla rete WiFi **KAIA.AI**.
4. Apri `http://192.168.4.1` nel browser, inserisci il tuo **SSID 2.4GHz** a 2.4 GHz e la **WiFi
   Password**, incolla l'IP del PC in **Local PC IPv4** e fai clic su **Connect**.

   ![La pagina Kaia.ai Robot Configurator.](yt:fHPyjVdTNg4@6:51)

5. Ricollega il PC al tuo WiFi locale.
6. Nel Serial Monitor il robot stampa `Connecting to WiFi ...`; se resta bloccato, premi **EN**
   (reset). Una volta connesso, carica `/network.yaml`, stampa il modello della scheda e del LiDAR e
   ripete `Connecting to Micro-ROS agent 192.168.1.139 ...` con l'IP del tuo PC. È normale: ROS2 non
   è ancora in esecuzione.

   ![Il robot si collega alla tua rete WiFi.](yt:fHPyjVdTNg4@7:28)

## Installa Docker Engine

1. Apri la pagina di Docker [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
2. Sotto **Install using the apt repository**, copia il passaggio 1 (*Set up Docker's apt
   repository*) ed eseguilo nel terminale. Copialo dalla pagina di Docker, perché lo aggiornano.

   ![Copia il passaggio 1 dalla pagina di Docker.](yt:fHPyjVdTNg4@7:51)

3. Esegui il passaggio 2 (*Install the Docker packages*). Al momento del video era:

    ```bash
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

   ![Installazione dei pacchetti Docker.](yt:fHPyjVdTNg4@8:13#crop=0.28,0.35,0.66,0.47)

4. Provalo; dovresti vedere **Hello from Docker!**:

    ```bash
    sudo docker run hello-world
    ```

   ![Docker installato.](yt:fHPyjVdTNg4@8:31#crop=0.28,0.35,0.66,0.47)

!!! note
    Qui ogni comando `docker` inizia con `sudo`. Per farne a meno, vedi i
    [Linux post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) di Docker.

## Scarica l'immagine del software del robot

1. Tieni aperto [github.com/kaiaai/kaiaai](https://github.com/kaiaai/kaiaai) alla sezione **Launch
   ROS2/Kaia.ai (Docker only)**; le sue righe `# Ubuntu` sono i comandi qui sotto.
2. Scarica l'immagine (diversi gigabyte):

    ```bash
    sudo docker pull kaiaai/kaiaai:iron
    ```

   ![Download di kaiaai/kaiaai:iron.](yt:fHPyjVdTNg4@8:54)

## Installa Terminator

**Terminator** divide una finestra nelle tre o quattro shell che ti serviranno.

1. Installalo:

    ```bash
    sudo apt install terminator
    ```

   ![Installazione di Terminator.](yt:fHPyjVdTNg4@9:13)

2. Aggiungi **Terminator** ai preferiti e avvialo.
3. Premi **Ctrl+Shift+O** (oppure fai clic destro, **Split Horizontally**) per dividerlo in due riquadri.

   ![Ctrl+Shift+O divide la finestra.](yt:fHPyjVdTNg4@9:37)

## Avvia il software del robot

1. Nel riquadro **in alto**, avvia il container (la versione Ubuntu del `docker run` del capitolo 3):

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

   Rispetto a Windows:

   - `-v ~/maps:/root/maps` salva le mappe in `~/maps` invece che in `c:\maps`.
   - `-p 8888:8888/udp` è la porta dell'agente micro-ROS del robot; `-p 4430:4430/tcp` è la stessa
     porta aggiuntiva di Windows.
   - `-e DISPLAY`, `-e QT_X11_NO_MITSHM=1` e i volumi `/tmp/.X11-unix` e `${XAUTHORITY}` permettono
     a RViz di disegnare sul tuo desktop, quindi non serve un server X.

2. Nel riquadro **in basso**, apri una seconda shell nel container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

   ![Entrambi i riquadri al prompt del container, root@...:/ros_ws#.](yt:fHPyjVdTNg4@10:17#crop=0.39,0.22,0.61,0.5)

## Metti in funzione il robot

Da qui in poi tutto funziona come nel capitolo 3.

1. Nel riquadro in alto, avvia la messa in funzione:

    ```bash
    ros2 launch kaiaai_bringup physical.launch.py
    ```

   ![L'agente micro-ROS si avvia sulla porta 8888.](yt:fHPyjVdTNg4@10:23#crop=0.39,0.22,0.61,0.45)

2. Scollega il cavo USB, monta il LiDAR se l'avevi tolto e accendi il robot (**ON**).

3. Il robot si connette, il riquadro in alto stampa la telemetria e il LiDAR gira.

   ![Il LiDAR gira quando il robot si connette.](yt:fHPyjVdTNg4@10:41)

    !!! note
        Le righe occasionali `1 message(s) lost` e `RESULT_CRC_ERROR` sono pacchetti WiFi persi e
        non fanno danni. Se scorrono di continuo o RViz si blocca, vedi "Errori CRC frequenti"
        nell'appendice B.

4. Nel riquadro in basso, avvia la teleoperazione da tastiera:

    ```bash
    ros2 run kaiaai_teleop teleop_keyboard
    ```

   **w** va avanti, **x** va indietro, **a** e **d** girano a sinistra e a destra, **spazio** ferma il robot.

   ![Teleoperazione nel riquadro in basso.](yt:fHPyjVdTNg4@10:53#crop=0.39,0.22,0.61,0.78)

## Visualizza il robot

1. Fai clic destro sul riquadro in alto, scegli **Split Horizontally** e apri un'altra shell nel container:

    ```bash
    sudo docker exec -it makerspet bash
    ```

2. Avvia la visualizzazione:

    ```bash
    ros2 launch kaiaai_bringup monitor_robot.launch.py
    ```

   ![Tre riquadri: messa in funzione, monitoraggio e teleoperazione.](yt:fHPyjVdTNg4@11:30#crop=0.39,0.2,0.61,0.8)

3. RViz mostra la scansione del LiDAR e una freccia rossa di direzione. Guida dal riquadro della
   teleoperazione e guarda la scansione muoversi.

   ![RViz durante la guida con d, a e spazio.](yt:fHPyjVdTNg4@11:44)

## Spegni tutto

1. Chiudi RViz.
2. Premi **Ctrl+C** in ogni riquadro.
3. Digita `exit` nel riquadro in alto. `--rm` rimuove il container e chiude le altre shell. Chiudi
   Terminator.

   ![Ctrl+C in ogni riquadro, poi exit nel riquadro in alto.](yt:fHPyjVdTNg4@12:14#crop=0.39,0.2,0.61,0.8)

La prossima volta basta avviare il container, eseguire `physical.launch.py` e accendere il robot. Nei
capitoli successivi, usa il `sudo docker run` di questo capitolo dove mostrano quello per Windows.

!!! tip "Mappatura su Ubuntu"
    Le mappe salvate in `/root/maps` nel container finiscono in `~/maps` sul tuo PC. Per la
    simulazione, togli `-p 4430:4430/tcp`:

    ```bash
    sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
    ```

## Alternative

**ROS2 senza Docker.** Su Ubuntu 22.04, installa ROS2 Iron e i pacchetti Kaia.ai con due script da
[github.com/kaiaai/install](https://github.com/kaiaai/install). Eseguili come utente normale; ti
chiedono la password quando serve `sudo`:

```
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_ros2_iron_ubuntu_22_04.sh
bash install_ros2_iron_ubuntu_22_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/iron/ubuntu/install_kaiaai_iron.sh
bash install_kaiaai_iron.sh
```

Dove questo capitolo esegue `sudo docker exec -it makerspet bash`, apri invece un normale terminale.

**ROS2 Jazzy.** L'immagine Jazzy, `kaiaai/kaiaai:jazzy`, si avvia su Linux con `start_jazzy.sh`:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/docker/utils/start_jazzy.sh
bash start_jazzy.sh
```

Senza Docker, su Ubuntu 24.04:

```
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_ros2_jazzy_ubuntu_24_04.sh
bash install_ros2_jazzy_ubuntu_24_04.sh
wget https://raw.githubusercontent.com/kaiaai/install/jazzy/ubuntu/install_kaiaai_jazzy.sh
bash install_kaiaai_jazzy.sh
```

!!! warning "Immagine Jazzy: aggiungi --ipc=host ogni volta che usi --net=host"
    L'immagine Jazzy fa passare i messaggi ROS2 attraverso la memoria condivisa, e `start_jazzy.sh`
    usa `--net=host`. Nel tuo `docker run` con `--net=host`, aggiungi `--ipc=host`. Senza, i nodi
    ROS2 fuori dal container (sul tuo PC o in un altro container `--net=host`) ne vedono i topic ma
    non ricevono messaggi. I nodi dentro il container, e il robot, funzionano in entrambi i casi.

**Raspberry Pi e altre schede ARM64.** L'immagine Docker è solo x86-64. Installa Ubuntu 22.04 sul Pi
ed esegui i due script Iron qui sopra (oppure segui le istruzioni ufficiali .deb di ROS2 Iron per
Ubuntu). Per Jazzy, usa Ubuntu 24.04 e i due script Jazzy.

**Ubuntu in una macchina virtuale su Windows.** Se WSL2 non funziona, puoi seguire questo capitolo in
una VM con Ubuntu 22.04. Non te lo consiglio: per la mia esperienza la VM rende ROS2 lento. Puoi
anche caricare il firmware da Windows (capitolo 3) e far girare nella VM solo ROS2.
