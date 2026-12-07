# 5. Lascia che il robot esplori e navighi da solo

Video (in inglese): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Ora il robot si guida da solo. Prima esplora casa tua e costruisce una mappa. Poi salvi la mappa e
fai clic su un punto qualsiasi in RViz; il robot pianifica un percorso, ci va ed evita gli ostacoli.

Il robot deve essere montato, messo in funzione e connesso al WiFi e al PC. Il capitolo 4 aiuta:
usa la stessa immagine Docker, gli stessi terminali e RViz. Calcola circa 30 minuti, passati
soprattutto a guardare il robot che esplora.

![Il robot passa da solo sotto una sedia; RViz mostra la mappa e il percorso pianificato.](yt:RCPUQmvS37Q@0:14)

## Prepara casa tua

Il LiDAR vede gli ostacoli solo su un piano orizzontale, all'altezza del sensore; tutto ciò che sta
più in basso è invisibile. Inoltre il robot si blocca sui tappeti spessi e sulle soglie alte.

1. Togli gli oggetti bassi, o coprili con del cartone perché il LiDAR li veda.
2. Togli o blocca i tappeti spessi e le soglie alte.

![Copri gli ostacoli bassi con del cartone, o toglili.](yt:81-9q7QfkHs@0:44)

![Togli i tappeti spessi.](yt:81-9q7QfkHs@0:46)

!!! update "Dopo la registrazione del video"
    Prepara anche quanto segue:

    - Copri (per esempio con del cartone) gli oggetti che il LiDAR non riesce a rilevare: neri
      (non riflettenti), trasparenti, troppo bassi per il piano del laser, troppo piccoli (come una
      rete fine e rada), specchi e oggetti molto riflettenti, e oggetti sotto una forte luce nel
      vicino infrarosso (luce del sole, lampadine a incandescenza).
    - Il robot non supera tappeti spessi né soglie più alte di circa 5 mm (1/5″).
    - Durante la mappatura tieni la scena ferma; per esempio, non aprire né chiudere le porte.
    - Fai ordine e lascia molto spazio tra gli ostacoli.
    - Blocca le rampe inclinate: inclinano il piano del laser del LiDAR e rovinano la mappa.

## Avvia il software di robotica

Userai tre finestre di comando: una per il container Docker e il collegamento con il robot, una per
mappatura e navigazione, e una per l'esplorazione e il salvataggio della mappa.

1. Apri Windows PowerShell, fai clic nella sua finestra e premi **Alt+Shift+-** per dividerla
   orizzontalmente. Ripeti finché hai tre riquadri: in alto, al centro e in basso.

2. Nella finestra in alto, avvia l'immagine Docker:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` condivide `c:\maps` del PC con il container, così la mappa salvata
   sopravvive quando il container si ferma.

![Avvia l'immagine Docker nella finestra in alto.](yt:81-9q7QfkHs@1:16)

!!! tip
    Avvia prima il server X: lancia **XLaunch** dal desktop con display number `0` (capitolo 2).
    Senza, RViz non riesce ad aprire la sua finestra.

!!! update "Dopo la registrazione del video"
    Accanto a `kaiaai/kaiaai:iron` è disponibile anche un'immagine ROS 2 Jazzy,
    `kaiaai/kaiaai:jazzy`. Per usarla, cambia il tag alla fine del comando.

3. Fai Ctrl+clic sul link di aiuto `https://github.com/kaiaai/kaiaai` che stampa il container. Lì,
   sotto **Command cheat sheets**, trovi ogni comando di questo capitolo, pronto da copiare e
   incollare.

![Fai Ctrl+clic sul link di aiuto per aprire il riferimento dei comandi.](yt:81-9q7QfkHs@1:24)

4. In ciascuna delle altre due finestre, apri una shell Bash dentro il container:

    ```
    docker exec -it makerspet bash
    ```

![Apri una shell Bash nelle finestre al centro e in basso.](yt:81-9q7QfkHs@1:30)

## Collegati al robot

1. Nella finestra in alto, avvia la comunicazione con il robot:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Avvia la comunicazione con il robot nella finestra in alto.](yt:81-9q7QfkHs@1:48)

2. Accendi il robot e appoggialo sul pavimento. Quando si connette al WiFi e al PC, la finestra in
   alto stampa i suoi messaggi.

![Il robot è connesso: la finestra in alto mostra i suoi messaggi.](yt:81-9q7QfkHs@2:02)

## Lascia che il robot esplori e crei una mappa

1. Nella finestra al centro, avvia mappatura, navigazione e visualizzazione. `slam:=True` costruisce
   una nuova mappa mentre naviga (SLAM: localizzazione e mappatura simultanee):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Avvia mappatura e navigazione nella finestra al centro.](yt:81-9q7QfkHs@2:14)

2. RViz si apre con l'inizio della mappa e il pannello **Navigation 2** a sinistra.

![RViz con l'inizio della mappa e il pannello Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Nella finestra in basso, avvia l'esplorazione:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Avvia l'esplorazione nella finestra in basso.](yt:81-9q7QfkHs@2:34)

4. Guarda il robot che esplora. Il software continua a mandarlo verso le *frontiere*, i bordi tra
   le zone mappate e quelle sconosciute, finché non resta niente da esplorare.

![La mappa cresce mentre il robot esplora.](yt:81-9q7QfkHs@2:52)

5. Quando non restano frontiere, il robot torna al punto di partenza e la finestra in basso riporta
   `All frontiers traversed/tried out, stopping.`

![Esplorazione finita: la mappa è completa.](yt:81-9q7QfkHs@2:56)

## Salva la mappa

1. Premi Ctrl+C nella finestra in basso per fermare l'esplorazione.

2. Nella stessa finestra, salva la mappa:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Cerca `Map saved successfully`. La mappa è composta da due file, `/root/maps/map.pgm`
   (l'immagine) e `/root/maps/map.yaml` (le sue impostazioni), presenti anche in `c:\maps` sul PC.

![Il salvataggio della mappa riporta il successo.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Manda il robot a destinazione

La navigazione è ancora attiva con la nuova mappa, quindi puoi subito mandare il robot in giro.

1. Fai clic su **Nav2 Goal** nella barra degli strumenti di RViz.

![Fai clic su Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Fai clic e tieni premuto sulla mappa nel punto dove vuoi che vada il robot.
3. Trascina per impostare la direzione verso cui deve guardare all'arrivo (la freccia verde).
4. Rilascia e guarda il robot che va da solo.

<div class="pair" markdown="1">
![Fai clic e tieni premuto sulla destinazione.](yt:81-9q7QfkHs@3:26)
![Trascina per impostare l'orientamento, poi rilascia.](yt:81-9q7QfkHs@3:28)
</div>

![Il robot segue il percorso pianificato (la linea sottile) fino all'obiettivo.](yt:81-9q7QfkHs@3:30)

5. Prova qualche altra destinazione.

## Naviga da solo con la mappa salvata

La prossima volta salta l'esplorazione e carica la mappa salvata.

1. Premi Ctrl+C nella finestra al centro per fermare mappatura e navigazione.

2. Nella finestra al centro, avvia la navigazione con la mappa salvata:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Avvia la navigazione con la mappa salvata.](yt:81-9q7QfkHs@4:06)

3. RViz mostra la mappa salvata. Il robot non sa ancora dove si trova, quindi il pannello
   **Navigation 2** mostra `unknown`.

4. Fai clic su **2D Pose Estimate** nella barra degli strumenti.

![Fai clic su 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Fai clic e tieni premuto nella posizione *attuale* del robot sulla mappa, trascina nella
   direzione verso cui guarda e rilascia.

![Fai clic nella posizione del robot e trascina per farne coincidere l'orientamento.](yt:81-9q7QfkHs@4:28)

6. Compare una nuvola di frecce verdi: le ipotesi del robot sulla sua posizione. Si stringe mentre
   il robot si muove e confronta le letture del LiDAR con la mappa. Il robot è pronto.

![La nuvola verde di particelle mostra la posizione stimata.](yt:81-9q7QfkHs@4:32)

7. Imposta una destinazione con **Nav2 Goal**, come prima.

8. Il pannello **Navigation 2** mostra se navigazione e localizzazione sono `active`, il tempo
   stimato di arrivo, la distanza rimanente, il tempo impiegato e il numero di recovery.

![Il pannello Navigation 2 mostra lo stato della navigazione.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Spegni tutto

1. Premi Ctrl+C in ogni finestra.

2. Scrivi `exit` nella finestra in alto per fermare il container Docker. È stato avviato con
   `--rm`, quindi viene rimosso; la tua mappa è al sicuro in `c:\maps`.

3. Chiudi PowerShell.

## Se la navigazione fallisce: errori "Goal Failed"

**Goal Failed** significa che il robot non ha trovato un percorso sicuro fino all'obiettivo. Di
solito gli ostacoli sono troppo vicini tra loro. Il robot vuole molto spazio intorno a sé: se il
percorso passa troppo vicino a un ostacolo, anche senza toccarlo, il robot si rifiuta di muoversi.

Per risolvere:

- Crea una mappa pulita. Se è storta o disordinata, mappa di nuovo guidando piano.
- Togli gli ostacoli.
- Lascia molto spazio tra quelli che restano.

![Una mappa bella e pulita.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    La navigazione fallisce anche se il PC è troppo lento. Fai attenzione a errori come
    `Transform data too old when converting from odom to map`: l'elaborazione dell'odometria ha
    richiesto troppo tempo. Chiudi gli altri programmi pesanti, o usa un PC più veloce.

## Regolare la navigazione

Per regolare mappatura e navigazione, modifica `navigation.yaml`. Dentro il container si trova qui:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

La regolazione richiede di sperimentare; cerca "ROS2 Nav2 tuning" per trovare dei tutorial. Le
impostazioni che probabilmente cambierai:

- **Velocità.** La velocità in autonomia la imposta il controller di Nav2, non la teleoperazione.
  In `controller_server`, sotto `FollowPath`:
  - `max_vel_x`: velocità massima in avanti in m/s (predefinita 0.22). Alzala gradualmente, per
    esempio a 0.30, e imposta `max_speed_xy` allo stesso valore.
  - `max_vel_theta`: velocità massima di rotazione in rad/s (predefinita 1.0).
  - `acc_lim_x` e `acc_lim_theta`: facoltativamente, raggiungi prima la velocità desiderata.
- **Raggio di inflazione.** Quanto il robot si tiene lontano dagli ostacoli. Più grande è più
  sicuro, ma causa più errori "Goal Failed" negli spazi stretti.

!!! warning
    Tieni `max_vel_x` ben sotto 0.4 m/s, il limite meccanico della trasmissione (motore da 200 RPM,
    ridotto al 90%). Una velocità più alta lascia anche meno tempo al pianificatore per reagire,
    quindi alza i valori a piccoli passi e prova ogni modifica.

Per applicare le modifiche, riavvia il launch della navigazione (Ctrl+C, poi avvialo di nuovo). Il
container `--rm` perde le tue modifiche quando si ferma; per conservarle, fanne il commit nella tua
immagine da una finestra di comando di Windows prima di uscire:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Hai trovato valori migliori di quelli predefiniti di `navigation.yaml`? Condividili nel forum di
    supporto di Maker's Pet.

!!! note "Usare più di un robot"
    Avvia un container Docker per ogni robot, ciascuno con un `--name` e una porta UDP dell'host
    diversi, e punta la configurazione WiFi di ogni robot alla sua porta. Per esempio (le altre
    opzioni come sopra):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Poi apri una shell con `docker exec -it makerspet1 bash` o `docker exec -it makerspet2 bash`.
