# 6. In der Simulation üben (ohne Roboter)

Video (auf Englisch): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Begleitartikel (auf Englisch): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Dieses Kapitel kannst du jederzeit nach der Installation der PC-Software durcharbeiten, sogar bevor
dein Bausatz ankommt. Ein simulierter Maker's Pet Mini fährt in Gazebo, einem 3D-Robotersimulator,
durch ein simuliertes Wohnzimmer. Er "sieht" mit einem simulierten LiDAR und nutzt dieselbe
ROS2-Software für Kartierung (SLAM) und Navigation (Nav2) wie der echte Roboter. Du wirst:

1. den Docker-Container und die Gazebo-Simulation starten,
2. den Roboter mit der Tastatur steuern,
3. SLAM und Nav2 starten und zusehen, wie die Karte in RViz entsteht,
4. den Roboter zu Zielen auf der Karte schicken, bis der Raum erkundet ist,
5. die Karte auf deinem PC speichern.

Sobald die Software installiert ist, dauert das etwa 15 Minuten. Das Video wurde unter Windows
aufgenommen; die Ubuntu-Befehle aus dem Begleitartikel sind ebenfalls enthalten.

!!! note "Was du vorher brauchst"
    - **Windows-PC:** WSL2, Docker Desktop, den X-Server VcXsrv (XLaunch), Windows PowerShell und
      das Docker-Image `kaiaai/kaiaai:iron`, installiert wie in Kapitel 2.
    - **Ubuntu-PC:** Docker Engine, Terminator und das Image `kaiaai/kaiaai:iron`, wie in Kapitel 8.
    - In beiden Fällen überspringst du die Schritte zu Arduino und Firmware.
    - Optional: [XnView](https://www.xnview.com/) (oder ein anderes Programm, das `.pgm` anzeigt),
      um die gespeicherte Karte anzusehen.

## Docker, den X-Server und PowerShell starten (Windows)

1. Starte **Docker Desktop** und warte, bis "Starting the Docker Engine…" abgeschlossen ist.
2. Prüfe auf der Registerkarte **Images**, dass `kaiaai/kaiaai` mit dem Tag `iron` aufgeführt ist.
   Falls nicht, lade es wie in Kapitel 2 herunter.

![Docker Desktop läuft mit dem Image kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Starte **XLaunch**. Lass **Multiple windows** ausgewählt, setze **Display number** auf `0`
   (nicht den Standardwert `-1`) und schließe den Assistenten wie in Kapitel 2 ab. Die Fenster von
   Gazebo und RViz erscheinen auf diesem X-Server.

![Setze in XLaunch die Display-Nummer auf 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Starte **Windows PowerShell**.

!!! tip
    Der folgende `docker run`-Befehl gibt `C:\maps` als `/root/maps` für den Container frei, damit
    Karten, die du in Docker speicherst, auf deinem PC landen.

## Den Docker-Container starten

1. Starte in PowerShell den Container (kopiere den Befehl aus dem Begleitartikel, um Tippfehler zu
   vermeiden):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   Die Eingabeaufforderung ändert sich zu etwas wie `root@655461ab2cde:/ros_ws#`. Dank
   `--name makerspet` kannst du später weitere Terminals im selben Container öffnen.

![Der Container läuft; die Eingabeaufforderung beginnt mit root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Öffne zwei weitere Terminals. Ich teile das Fenster in Teilfenster (in Windows Terminal mit
   **Alt+Shift+-**); Tabs oder eigene Fenster gehen auch.
3. Wechsle in jedem neuen Terminal in den laufenden Container:

    ```
    docker exec -it makerspet bash
    ```

![Ein zweites Teilfenster, mit docker exec im selben Container geöffnet.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Ein neues Teilfenster oder ein neuer Tab startet in der normalen PowerShell
    (`PS C:\Users\...>`), in der ROS2-Befehle nicht funktionieren. Führe zuerst
    `docker exec -it makerspet bash` aus und prüfe, dass die Eingabeaufforderung mit `root@`
    beginnt. Im Video ist mir genau dieser Fehler passiert.

![Hoppla: Dieser ros2-Befehl wurde in PowerShell eingegeben. Führe zuerst docker exec aus.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Auf einem Ubuntu-PC

Verwende stattdessen diese Befehle aus dem Begleitartikel (teile Terminator in drei Terminals):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Karten werden in `~/maps` gespeichert.

## Die Gazebo-Simulation starten

1. Starte im ersten Container-Terminal die simulierte Welt:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Warte auf das Gazebo-Fenster; der erste Start dauert eine Weile. Das Terminal gibt
   `Successfully spawned entity [makerspet_mini]` aus.

<div class="pair" markdown="1">
![Gazebo startet.](yt:7RVY4gUWgz4@2:08)
![Das simulierte Wohnzimmer; der Roboter ist die kleine rote Scheibe unten.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Ignoriere die Fehler von ALSA bzw. `Could not open playback device`: In Docker gibt es keine
    Soundkarte.

!!! tip "In Gazebo bewegen"
    Mit dem Mausrad zoomst du, durch Ziehen verschiebst du die Ansicht. Der große rote Ball ist nur
    ein Gegenstand; der Roboter ist die kleine rote Scheibe mit dem schwarzen LiDAR obendrauf.

## Den Roboter von Hand steuern

1. Starte im zweiten Container-Terminal die Fernsteuerung per Tastatur:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Sie listet ihre Tasten auf:

   - `w` / `x`: Lineargeschwindigkeit (vorwärts) erhöhen / verringern
   - `a` / `d`: Winkelgeschwindigkeit (Drehen) erhöhen / verringern
   - `s`: geradeaus fahren (Drehen beenden)
   - `Space`: sofort anhalten
   - `CAPS`: große Schritte
   - `Ctrl-C`: beenden

![teleop_keyboard neben Gazebo; die Tastenhilfe unten rechts.](yt:7RVY4gUWgz4@2:38)

3. Klicke in das Terminal der Fernsteuerung und fahre los. Jeder Tastendruck ändert die
   Geschwindigkeit ein wenig. Der Roboter behält diese Geschwindigkeit, bis du sie änderst; drücke
   **Space**, um anzuhalten.

![Den Roboter steuern; jeder Tastendruck gibt eine neue Geschwindigkeit aus.](yt:7RVY4gUWgz4@3:02)

## SLAM und Nav2 starten

Lass Gazebo und die Fernsteuerung weiterlaufen.

1. Führe im dritten Container-Terminal aus:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` verwendet die Uhr des Simulators; `slam:=True` erstellt eine neue Karte,
   statt eine gespeicherte zu laden.

![Der Befehl zum Starten der Navigation.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. RViz öffnet sich. Mit SLAM zeigt Localization `inactive` an; das ist so gewollt. Auf der Karte
   ist Weiß freier Boden, dunkle Umrisse sind Wände und Möbel, Graugrün ist unerkundet.

![RViz mit den Panels Displays und Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Die Fenster anordnen"
    Ich blende die Seitenpanels von RViz mit dem kleinen Pfeil am linken Kartenrand aus und lege
    Gazebo nach links, RViz nach rechts und die Terminals darunter. Ist RViz zu schmal, versteckt
    sich die Schaltfläche **Nav2 Goal** hinter einem `»` in der Werkzeugleiste; mach das Fenster
    breiter.

3. Fahre mit der Fernsteuerung ein wenig herum und sieh zu, wie die Karte wächst.

![Fahren mit der Fernsteuerung, während SLAM die Karte erstellt.](yt:7RVY4gUWgz4@5:34)

4. Bevor du den Roboter selbst fahren lässt, beende die Fernsteuerung mit **Ctrl-C**, sonst
   streiten sich Fernsteuerung und Nav2 um die Geschwindigkeitsbefehle.

![Fernsteuerung mit Ctrl-C beendet.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Den Roboter zu Zielen schicken

1. Klicke in der RViz-Werkzeugleiste auf **Nav2 Goal**.

![Die Schaltfläche Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Klicke mit der linken Maustaste auf die Stelle, zu der der Roboter fahren soll, und halte sie
   gedrückt.
3. Ziehe in die Richtung, in die er bei der Ankunft schauen soll. Ein grüner Pfeil zeigt das Ziel.
4. Lass los.

![Klicken, halten und ziehen; der grüne Pfeil ist das Ziel.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. Nav2 plant einen Weg (dünne rosa Linie), und der Roboter folgt ihm. Bei der Ankunft gibt das
   Navigationsterminal `Reached the goal!` / `Goal succeeded` aus.

![Nav2 plant einen Weg, und der Roboter folgt ihm.](yt:7RVY4gUWgz4@6:46)

6. Setze weiter Ziele, am besten am Rand des erkundeten (weißen) Bereichs, damit der LiDAR neue
   Teile des Raums sieht.

<div class="pair" markdown="1">
![Ein weit entferntes Ziel in einer unerkundeten Ecke.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![Nav2 plant einen Weg um die Möbel herum.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Wenn der Roboter feststeckt"
    Wenn der Zähler **Recoveries** im Panel Navigation 2 steigt, blende das Seitenpanel ein, klicke
    auf **Cancel** und gib ein näheres Ziel vor.

![Ein Ziel abbrechen.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Wiederhole das, bis die Wände einen geschlossenen Umriss bilden und darin kein Graugrün mehr
   übrig ist.

![Die fertige Karte.](yt:7RVY4gUWgz4@9:24)

!!! note
    Du kannst den ganzen Raum auch von Hand mit `teleop_keyboard` kartieren; SLAM funktioniert so
    oder so.

## Die Karte speichern

1. Führe in einem freien Container-Terminal aus:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![Der Befehl zum Speichern der Karte.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Warte auf `Map saved successfully`. `map.pgm` (das Kartenbild) und `map.yaml` (Größe, Auflösung,
   Ursprung) landen in `/root/maps`, also in `C:\maps` unter Windows oder in `~/maps` unter Ubuntu.

![Karte gespeichert: /root/maps/map.pgm und map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Öffne `map.pgm` in XnView, um sie anzusehen.

![Die gespeicherte Karte in XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Alles beenden

1. Schließe RViz. Wenn du gefragt wirst, ob `navigation.rviz` gespeichert werden soll, klicke auf
   **Discard**, es sei denn, du wolltest das Layout ändern.

![RViz schließen: Klicke auf Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Drücke **Ctrl-C** im Navigations- und im Gazebo-Terminal und warte, bis sie beendet sind.
3. Gib in jedem Container-Terminal `exit` ein. Verlässt du das Terminal mit `docker run`, stoppt
   der Container, und `--rm` löscht ihn. Deine Karte ist in `C:\maps` (bzw. `~/maps`) auf deinem PC
   sicher.

![Den Container mit exit verlassen.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
