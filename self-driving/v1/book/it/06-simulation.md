# 6. Esercitati in simulazione (senza robot)

Video (in inglese): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Articolo di approfondimento (in inglese): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Puoi fare questo capitolo in qualsiasi momento dopo aver installato il software sul PC, anche prima
che arrivi il kit. Un robot Maker's Pet Mini simulato gira per un soggiorno simulato in Gazebo, un
simulatore 3D di robot. "Vede" con un LiDAR simulato ed esegue lo stesso software ROS2 di mappatura
(SLAM) e navigazione (Nav2) del robot vero. Ecco cosa farai:

1. avviare il container Docker e la simulazione Gazebo,
2. guidare il robot dalla tastiera,
3. avviare SLAM e Nav2 e guardare la mappa che si costruisce in RViz,
4. mandare il robot verso obiettivi sulla mappa finché la stanza non è esplorata,
5. salvare la mappa sul PC.

Ci vogliono circa 15 minuti, una volta installato il software. Il video è registrato su Windows;
sono inclusi anche i comandi per Ubuntu dell'articolo di approfondimento.

!!! note "Che cosa ti serve prima"
    - **PC Windows:** WSL2, Docker Desktop, il server X VcXsrv (XLaunch), Windows PowerShell e
      l'immagine Docker `kaiaai/kaiaai:iron`, installati come nel capitolo 2.
    - **PC Ubuntu:** Docker Engine, Terminator e l'immagine `kaiaai/kaiaai:iron`, come nel
      capitolo 8.
    - In entrambi i casi, salta i passaggi su Arduino e firmware.
    - Facoltativo: [XnView](https://www.xnview.com/) (o un qualsiasi visualizzatore di `.pgm`) per
      guardare la mappa salvata.

## Avvia Docker, il server X e PowerShell (Windows)

1. Avvia **Docker Desktop** e aspetta che finisca "Starting the Docker Engine…".
2. Nella scheda **Images**, controlla che ci sia `kaiaai/kaiaai` con il tag `iron`. Se non c'è,
   scaricala con pull come nel capitolo 2.

![Docker Desktop è in esecuzione con l'immagine kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Avvia **XLaunch**. Lascia **Multiple windows**, imposta **Display number** a `0` (non il
   predefinito `-1`) e completa la procedura guidata come nel capitolo 2. Le finestre di Gazebo e
   RViz compaiono su questo server X.

![In XLaunch, imposta il display number a 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Avvia **Windows PowerShell**.

!!! tip
    Il comando `docker run` qui sotto condivide `C:\maps` con il container come `/root/maps`, così
    le mappe che salvi in Docker finiscono sul tuo PC.

## Avvia il container Docker

1. In PowerShell, avvia il container (copia il comando dall'articolo di approfondimento per evitare
   errori di battitura):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   Il prompt diventa qualcosa come `root@655461ab2cde:/ros_ws#`. `--name makerspet` ti permette di
   aprire in seguito altri terminali nello stesso container.

![Il container è in esecuzione; il prompt inizia con root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Apri altri due terminali. Io divido la finestra in riquadri (in Windows Terminal, premi
   **Alt+Shift+-**); vanno bene anche schede o finestre.
3. In ciascuno dei nuovi terminali, entra nel container in esecuzione:

    ```
    docker exec -it makerspet bash
    ```

![Un secondo riquadro aperto nello stesso container con docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Un nuovo riquadro o una nuova scheda parte in PowerShell semplice (`PS C:\Users\...>`), dove i
    comandi ROS2 non funzionano. Esegui prima `docker exec -it makerspet bash` e controlla che il
    prompt inizi con `root@`. Nel video ho fatto proprio questo errore.

![Ops: questo comando ros2 è scritto in PowerShell. Esegui prima docker exec.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Su un PC Ubuntu

Usa invece questi comandi dell'articolo di approfondimento (dividi Terminator in tre terminali):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Le mappe vengono salvate in `~/maps`.

## Avvia la simulazione Gazebo

1. Nel primo terminale del container, avvia il mondo simulato:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Aspetta la finestra di Gazebo; il primo avvio richiede un po' di tempo. Il terminale stampa
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![Gazebo si sta avviando.](yt:7RVY4gUWgz4@2:08)
![Il soggiorno simulato; il robot è il piccolo disco rosso vicino al bordo inferiore.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Ignora gli errori ALSA / `Could not open playback device`: in Docker non c'è una scheda audio.

!!! tip "Muoversi in Gazebo"
    La rotellina del mouse fa lo zoom, trascinando sposti la vista. La grande palla rossa è solo un
    oggetto; il robot è il piccolo disco rosso con il LiDAR nero sopra.

## Guida il robot a mano

1. Nel secondo terminale del container, avvia la teleoperazione da tastiera:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Il programma elenca i suoi tasti:

   - `w` / `x`: aumenta / diminuisci la velocità lineare (in avanti)
   - `a` / `d`: aumenta / diminuisci la velocità angolare (di rotazione)
   - `s`: vai dritto (smetti di girare)
   - `Space`: arresto forzato
   - `CAPS`: passi grandi
   - `Ctrl-C`: esci

![teleop_keyboard accanto a Gazebo; l'aiuto dei tasti in basso a destra.](yt:7RVY4gUWgz4@2:38)

3. Fai clic nel terminale della teleoperazione e guida. Ogni pressione di tasto cambia un po' la
   velocità. Il robot mantiene quella velocità finché non la cambi; premi **Space** per fermarlo.

![Guida del robot; ogni pressione di tasto stampa una nuova velocità.](yt:7RVY4gUWgz4@3:02)

## Avvia SLAM e Nav2

Lascia in esecuzione Gazebo e la teleoperazione.

1. Nel terzo terminale del container, esegui:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` usa l'orologio del simulatore; `slam:=True` costruisce una nuova mappa
   invece di caricarne una salvata.

![Il comando di avvio della navigazione.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. Si apre RViz. Con SLAM, Localization mostra `inactive`; è normale. Sulla mappa, il bianco è
   pavimento libero, i contorni scuri sono pareti e mobili, il grigio-verde è inesplorato.

![RViz con i pannelli Displays e Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Disporre le finestre"
    Nascondo i pannelli laterali di RViz con la piccola freccia sul bordo sinistro della mappa e
    metto Gazebo a sinistra, RViz a destra e i terminali sotto. Se RViz è troppo stretto, il
    pulsante **Nav2 Goal** si nasconde dietro un `»` nella barra degli strumenti; allarga la
    finestra.

3. Guida un po' in giro con la teleoperazione e guarda la mappa che cresce.

![Guida con la teleoperazione mentre SLAM costruisce la mappa.](yt:7RVY4gUWgz4@5:34)

4. Prima di lasciare che il robot si guidi da solo, ferma la teleoperazione con **Ctrl-C**,
   altrimenti teleoperazione e Nav2 si contenderanno i comandi di velocità.

![Teleoperazione fermata con Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Manda il robot verso degli obiettivi

1. Fai clic su **Nav2 Goal** nella barra degli strumenti di RViz.

![Il pulsante Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Fai clic con il tasto sinistro e tieni premuto nel punto dove vuoi che vada il robot.
3. Trascina verso la direzione in cui deve guardare all'arrivo. Una freccia verde mostra
   l'obiettivo.
4. Rilascia.

![Fai clic, tieni premuto e trascina; la freccia verde è l'obiettivo.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 pianifica un percorso (sottile linea rosa) e il robot lo segue. All'arrivo il terminale
   della navigazione stampa `Reached the goal!` / `Goal succeeded`.

![Nav2 pianifica un percorso e il robot lo segue.](yt:7RVY4gUWgz4@6:46)

6. Continua a impostare obiettivi, meglio se sul bordo della zona esplorata (bianca), così il LiDAR
   vede nuove parti della stanza.

<div class="pair" markdown="1">
![Un obiettivo lontano, in un angolo inesplorato.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 pianifica un percorso che aggira i mobili.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Se il robot si blocca"
    Se il contatore **Recoveries** nel pannello Navigation 2 sale, mostra il pannello laterale, fai
    clic su **Cancel** e dai un obiettivo più vicino.

![Annullare un obiettivo.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Ripeti finché le pareti formano un contorno chiuso senza grigio-verde rimasto all'interno.

![La mappa finita.](yt:7RVY4gUWgz4@9:24)

!!! note
    Puoi anche mappare tutta la stanza a mano con `teleop_keyboard`; SLAM funziona in entrambi i
    modi.

## Salva la mappa

1. In un terminale libero del container, esegui:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Il comando per salvare la mappa.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Aspetta `Map saved successfully`. `map.pgm` (l'immagine della mappa) e `map.yaml` (dimensioni,
   risoluzione, origine) finiscono in `/root/maps`, cioè `C:\maps` su Windows o `~/maps` su Ubuntu.

![Mappa salvata: /root/maps/map.pgm e map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Apri `map.pgm` in XnView per vederla.

![La mappa salvata in XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Spegni tutto

1. Chiudi RViz. Quando ti chiede di salvare `navigation.rviz`, fai clic su **Discard** (scarta), a
   meno che tu non volessi cambiare la disposizione.

![Chiusura di RViz: fai clic su Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Premi **Ctrl-C** nei terminali della navigazione e di Gazebo e aspetta che terminino.
3. Scrivi `exit` in ogni terminale del container. Uscire da quello del `docker run` ferma il
   container, e `--rm` lo cancella. La tua mappa è al sicuro in `C:\maps` (o `~/maps`) sul PC.

![Uscita dal container con exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
