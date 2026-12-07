# 4. Mappa casa tua guidando il robot

Video (in inglese): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

In questo capitolo guidi il robot per casa con la tastiera del PC mentre ROS2 costruisce una mappa
dalle scansioni del LiDAR, poi salvi la mappa sul PC. Nel prossimo capitolo il robot usa questa
mappa per guidarsi da solo.

Ti servono il robot montato, flashato e connesso (capitoli 1–3), più Docker Desktop, VcXsrv e
PowerShell sul tuo PC Windows. Mappare una o due stanze richiede circa 15–30 minuti.

![Il robot mappa le stanze con il suo LiDAR, poi si guida da solo usando quella mappa.](yt:7uo4BGxWHCA@0:05)

## Prepara casa tua

Un LiDAR vede una sola sottile fetta orizzontale all'altezza del suo laser, quindi alcune cose per
lui sono invisibili.

!!! update "Dopo la registrazione del video"
    - Copri, per esempio con del cartone, gli oggetti che il LiDAR non riesce a rilevare: neri
      (non riflettenti), trasparenti, troppo bassi per arrivare al piano del laser, molto sottili o
      radi (rete fitta), illuminati forte da luce nel vicino infrarosso (luce del sole, lampadine a
      incandescenza), e specchi od oggetti molto riflettenti.
    - Il robot non supera tappeti spessi né soglie più alte di circa 5 mm (1/5″).
    - Durante la mappatura tieni la scena ferma; per esempio, non aprire né chiudere le porte.
    - Fai ordine e lascia molto spazio tra gli ostacoli.
    - Blocca le rampe inclinate. Una rampa inclina il piano del laser e rovina la mappa.

## Avvia il software di robotica

1. Assicurati che Docker Desktop sia in esecuzione.

2. Avvia il server X, che serve a RViz per aprire la sua finestra: esegui XLaunch, lascia **Multiple
   windows**, imposta **Display number** a `0`, fai clic su **Next** nelle schermate successive e
   poi su **Finish**. La sua icona compare nell'area di notifica.

    ![In XLaunch, imposta il Display number a zero.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Apri Windows PowerShell.
4. Fai clic nella finestra di PowerShell e premi **Alt+Shift+-** per dividerla orizzontalmente.
   Ripeti finché hai tre riquadri: in alto, al centro e in basso.

5. Nella finestra **in alto**, avvia il software di robotica:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Rispetto al capitolo 3, questo comando aggiunge `-v c:\maps:/root/maps`, che condivide
    `C:\maps` di Windows con `/root/maps` (`~/maps`) nel container. Senza, `--rm` cancellerebbe la
    tua mappa all'uscita dal container.

    ![Avvia l'immagine Docker con la cartella delle mappe condivisa.](yt:7uo4BGxWHCA@1:23)

6. Nelle finestre **al centro** e **in basso**, apri delle shell nello stesso container:

    ```
    docker exec -it makerspet bash
    ```

    Ognuna mostra un prompt `root@...:/ros_ws#`.

    ![Apri altre due shell con docker exec.](yt:7uo4BGxWHCA@1:30)

7. Fai clic su `https://github.com/kaiaai/kaiaai` nel messaggio di avvio e scorri fino a
   **Command cheat sheets** › **Operate a physical robot** per copiare e incollare i comandi.

    ![Il promemoria dei comandi per un robot fisico.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Metti in funzione il robot

1. Nella finestra **in alto**, avvia ROS2 e l'agente micro-ROS a cui si collega il robot:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Avvia ROS2 e micro-ROS nella finestra in alto.](yt:7uo4BGxWHCA@1:52)

2. Accendi il robot e appoggialo sul pavimento.

    <div class="pair" markdown="1">
    ![Accendi l'interruttore di accensione.](yt:7uo4BGxWHCA@1:58)
    ![Appoggia il robot sul pavimento.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Quando il robot si connette, la finestra in alto stampa i suoi messaggi, compreso il modello del
   LiDAR.

    ![Il robot si è connesso.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Qualche riga `message(s) lost` e `RESULT_CRC_ERROR` ogni tanto è normale via WiFi. Per tenerle
    rare, dai al robot un segnale WiFi forte e tieni la rete tranquilla mentre il robot lavora: per
    esempio, non guardare video in streaming su un altro PC o telefono sullo stesso WiFi.

## Avvia la teleoperazione e la mappatura

1. Nella finestra **in basso**, avvia la teleoperazione da tastiera:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Avvia la teleoperazione nella finestra in basso.](yt:7uo4BGxWHCA@2:15)

2. Nella finestra **al centro**, avvia Nav2 con SLAM (localizzazione e mappatura simultanee) e
   RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Avvia la mappatura nella finestra al centro.](yt:7uo4BGxWHCA@2:27)

3. Dopo qualche secondo si apre RViz e mostra la mappa che comincia a formarsi.

    ![La mappa comincia a formarsi intorno al robot.](yt:7uo4BGxWHCA@2:38)

!!! note
    Il riferimento dei comandi elenca anche `ros2 launch kaiaai_bringup cartographer.launch.py`
    sotto "Create a map while driving manually". Il video usa `navigation.launch.py slam:=True`.

## Guida il robot e mappa casa tua

1. Fai clic nella finestra **in basso** perché riceva i tasti che premi.
2. Guida il robot:

    | Tasto | Azione |
    |---|---|
    | `w` / `x` | aumenta / diminuisci la velocità lineare (in avanti) |
    | `a` / `d` | aumenta / diminuisci la velocità angolare (di rotazione) |
    | `s` | vai dritto |
    | `CAPS` | passo grande |
    | `Space` | arresto forzato |
    | `CTRL-C` | esci |

    I tasti cambiano la velocità a passi; il robot continua a muoversi finché non la cambi o non
    premi `Space`.

    ![I tasti della teleoperazione.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Guida il più lentamente possibile. Il video usa 0.05 m/s e 0.2 rad/s, una o due pressioni di
   tasto da fermo.

    ![Guida piano per una mappa migliore.](yt:7uo4BGxWHCA@2:53)

4. Visita ogni stanza, seguendo le pareti e girando intorno ai mobili, finché la mappa non ha più
   buchi.

    ![La mappa cresce mentre il robot esplora (velocità 16×).](yt:7uo4BGxWHCA@3:10)

!!! update "Dopo la registrazione del video"
    **Mappa storta o deformata?** Guida e gira lentamente; i movimenti veloci deformano molto lo
    SLAM. Controlla i sensori con `ros2 launch kaiaai_bringup monitor_robot.launch.py`, e comincia
    con una stanza semplice (un solo ostacolo al centro).

    **La mappa si deforma o il robot ne esce?** Probabilmente la velocità delle ruote non
    corrisponde al comando, di solito per un PPR dell'encoder (impulsi per giro) sbagliato in
    `config.yaml`. Leggilo con `ros2 param get /pet motor.encoder.ppr`. Per misurarlo, conta i tick
    dell'encoder in un giro di ruota e dividi per 4 (il firmware moltiplica il PPR per 4 per i
    fronti in quadratura). Imposta il PPR corretto e un Max RPM raggiungibile, poi ricarica i dati
    dello sketch.

    **La scansione scivola di lato quando vai dritto?** Se la rotazione sembra giusta e l'odometria
    è calibrata, il LiDAR è montato ruotato rispetto al suo frame URDF. Aggiungi l'offset di
    imbardata (yaw) all'rpy del giunto del laser; per un LiDAR montato girato di 180°, aggiungi
    3.14 rad.

## Salva la mappa e spegni tutto

1. Fai clic nella finestra **in basso** e premi **Ctrl+C** per fermare la teleoperazione.

2. Nella stessa finestra, salva la mappa:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Questo scrive `map.pgm` (l'immagine) e `map.yaml` (risoluzione e origine) in `C:\maps`.
    Aspetta `Map saved successfully`.

    ![Salva la mappa.](yt:7uo4BGxWHCA@4:23.5)

    ![Mappa salvata correttamente.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Premi **Ctrl+C** nelle finestre al centro e in alto e aspetta che i processi terminino.

    ![Termina tutti i processi con Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Scrivi `exit` in ogni shell e chiudi PowerShell.
5. Spegni il robot.

!!! update "Dopo la registrazione del video"
    `--rm` scarta le modifiche fatte dentro il container (la tua mappa è al sicuro in `C:\maps`).
    Per conservare altre modifiche, come i file di configurazione modificati, fai il commit del
    container in esecuzione da un'altra finestra di PowerShell *prima* di uscirne:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Non fare il commit né pubblicare un'immagine che contiene segreti come le credenziali del tuo
    WiFi.

## Guarda la tua mappa

1. Apri Esplora file e scrivi `C:\maps` nella barra degli indirizzi.

    ![Vai in C:\maps in Esplora file.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm e map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Apri `map.pgm` con un visualizzatore che supporta il PGM: GIMP per Windows
   (https://www.gimp.org/downloads/), come nel video, o il più leggero XnView. Il bianco è spazio
   libero, il nero sono ostacoli, il grigio è inesplorato.

    ![La mappa in GIMP.](yt:7uo4BGxWHCA@5:12)

3. Se la mappa appare ruotata, usa **View › Flip & Rotate › Rotate 90° counter-clockwise** (o
   quella che serve) in GIMP.
   Questo ruota la vista, non il file.

    ![Ruota la vista in GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Non modificare e risalvare `map.pgm`. Il robot lo usa, insieme a `map.yaml`, nel prossimo
    capitolo.

Una mappa pulita ha pareti dritte, contorni chiusi e pochi puntini sparsi. Se la tua è molto più
disordinata, fai ordine, guida più piano e mappa di nuovo.

![Una mappa pulita.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Prossimo passo: lascia che il robot si guidi da solo usando questa mappa.
