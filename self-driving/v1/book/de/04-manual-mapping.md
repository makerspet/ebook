# 4. Deine Umgebung per Fernsteuerung kartieren

Video (auf Englisch): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

In diesem Kapitel steuerst du den Roboter mit der Tastatur deines PCs durch deine Wohnung, während
ROS2 aus seinen LiDAR-Scans eine Karte erstellt. Danach speicherst du die Karte auf deinem PC. Im
nächsten Kapitel nutzt der Roboter diese Karte, um selbst zu fahren.

Du brauchst den zusammengebauten, geflashten und verbundenen Roboter (Kapitel 1–3) sowie Docker
Desktop, VcXsrv und PowerShell auf deinem Windows-PC. Ein oder zwei Räume zu kartieren dauert etwa
15–30 Minuten.

![Der Roboter kartiert Räume mit seinem LiDAR und fährt dann anhand dieser Karte selbst.](yt:7uo4BGxWHCA@0:05)

## Deine Umgebung vorbereiten

Ein LiDAR sieht nur eine dünne waagerechte Schicht auf der Höhe seines Lasers, deshalb sind manche
Dinge für ihn unsichtbar.

!!! update "Seit der Videoaufnahme"
    - Schirme Gegenstände, die der LiDAR nicht erkennen kann, ab, zum Beispiel mit Karton: schwarze
      (nicht reflektierende), durchsichtige, zu niedrige (unterhalb der Laserebene), sehr dünne
      oder lückenhafte (feines Gitter), stark mit Nahinfrarotlicht beleuchtete (Sonnenlicht,
      Glühbirnen) sowie Spiegel und stark reflektierende Gegenstände.
    - Der Roboter kommt nicht über dicke Teppiche oder Schwellen, die höher als etwa 5 mm (1/5″)
      sind.
    - Halte die Umgebung während der Kartierung unverändert; öffne oder schließe zum Beispiel keine
      Türen.
    - Räume auf und lass viel Platz zwischen den Hindernissen.
    - Sperre schräge Rampen ab. Eine Rampe kippt die Laserebene und verdirbt die Karte.

## Die Robotersoftware starten

1. Stelle sicher, dass Docker Desktop läuft.

2. Starte den X-Server, den RViz zum Öffnen seines Fensters braucht: Führe XLaunch aus, lass
   **Multiple windows** ausgewählt, setze **Display number** auf `0`, klicke dich mit **Next** durch
   die übrigen Seiten und dann auf **Finish**. Sein Symbol erscheint im Infobereich der Taskleiste.

    ![Setze in XLaunch die Display number auf null.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Starte Windows PowerShell.
4. Klicke in das PowerShell-Fenster und drücke **Alt+Shift+-**, um es waagerecht zu teilen.
   Wiederhole das, bis du drei Teilfenster hast: oben, Mitte und unten.

5. Starte im **oberen** Fenster die Robotersoftware:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Gegenüber Kapitel 3 kommt hier `-v c:\maps:/root/maps` hinzu. Das gibt `C:\maps` unter Windows
    als `/root/maps` (`~/maps`) im Container frei. Ohne diese Option würde `--rm` deine Karte
    löschen, sobald der Container beendet wird.

    ![Starte das Docker-Image mit freigegebenem Kartenordner.](yt:7uo4BGxWHCA@1:23)

6. Öffne im **mittleren** und im **unteren** Fenster Shells im selben Container:

    ```
    docker exec -it makerspet bash
    ```

    Jedes zeigt eine Eingabeaufforderung `root@...:/ros_ws#`.

    ![Öffne mit docker exec zwei weitere Shells.](yt:7uo4BGxWHCA@1:30)

7. Klicke in der Startmeldung auf `https://github.com/kaiaai/kaiaai` und scrolle zu
   **Command cheat sheets** › **Operate a physical robot**, um Befehle zu kopieren und einzufügen.

    ![Der Spickzettel für einen echten Roboter.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Den Roboter in Betrieb nehmen

1. Starte im **oberen** Fenster ROS2 und den micro-ROS-Agenten, mit dem sich der Roboter verbindet:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Starte ROS2 und micro-ROS im oberen Fenster.](yt:7uo4BGxWHCA@1:52)

2. Schalte den Roboter ein und stelle ihn auf den Boden.

    <div class="pair" markdown="1">
    ![Schalte den Ein/Aus-Schalter ein.](yt:7uo4BGxWHCA@1:58)
    ![Stelle den Roboter auf den Boden.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Sobald sich der Roboter verbindet, zeigt das obere Fenster seine Meldungen an, darunter das
   LiDAR-Modell.

    ![Der Roboter hat sich verbunden.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Gelegentliche Zeilen mit `message(s) lost` und `RESULT_CRC_ERROR` sind über WLAN normal. Damit
    sie selten bleiben, sorge für ein starkes WLAN-Signal beim Roboter und halte das Netz ruhig,
    während der Roboter läuft: Streame zum Beispiel kein Video auf einem anderen PC oder Handy im
    selben WLAN.

## Fernsteuerung und Kartierung starten

1. Starte im **unteren** Fenster die Fernsteuerung per Tastatur:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Starte die Fernsteuerung im unteren Fenster.](yt:7uo4BGxWHCA@2:15)

2. Starte im **mittleren** Fenster Nav2 mit SLAM (simultane Lokalisierung und Kartierung) und
   RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Starte die Kartierung im mittleren Fenster.](yt:7uo4BGxWHCA@2:27)

3. RViz öffnet sich nach einigen Sekunden und zeigt, wie die Karte entsteht.

    ![Die Karte beginnt, sich um den Roboter herum aufzubauen.](yt:7uo4BGxWHCA@2:38)

!!! note
    Die Befehlsreferenz nennt unter "Create a map while driving manually" auch
    `ros2 launch kaiaai_bringup cartographer.launch.py`. Im Video wird
    `navigation.launch.py slam:=True` verwendet.

## Herumfahren und deine Umgebung kartieren

1. Klicke in das **untere** Fenster, damit es deine Tastendrücke empfängt.
2. Steuere den Roboter:

    | Taste | Aktion |
    |---|---|
    | `w` / `x` | Lineargeschwindigkeit (vorwärts) erhöhen / verringern |
    | `a` / `d` | Winkelgeschwindigkeit (Drehen) erhöhen / verringern |
    | `s` | geradeaus fahren |
    | `CAPS` | großer Schritt |
    | `Space` | sofort anhalten |
    | `CTRL-C` | beenden |

    Die Tasten ändern die Geschwindigkeit in Schritten; der Roboter fährt weiter, bis du sie
    änderst oder `Space` drückst.

    ![Die Tasten der Fernsteuerung.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Fahre so langsam wie möglich. Im Video sind es 0.05 m/s und 0.2 rad/s, also ein oder zwei
   Tastendrücke aus dem Stand.

    ![Fahre langsam, dann wird die Karte besser.](yt:7uo4BGxWHCA@2:53)

4. Fahre durch jeden Raum, an den Wänden entlang und um die Möbel herum, bis die Karte keine
   Lücken mehr hat.

    ![Die Karte wächst, während der Roboter erkundet (16-fache Geschwindigkeit).](yt:7uo4BGxWHCA@3:10)

!!! update "Seit der Videoaufnahme"
    **Karte schief oder verzerrt?** Fahre und drehe langsam; schnelle Bewegungen verzerren SLAM
    stark. Prüfe die Sensoren mit `ros2 launch kaiaai_bringup monitor_robot.launch.py` und beginne
    mit einem einfachen Raum (ein Hindernis in der Mitte).

    **Karte verzerrt sich oder der Roboter driftet aus ihr heraus?** Wahrscheinlich passt die
    Radgeschwindigkeit nicht zum Befehl, meist wegen eines falschen Encoder-PPR (Impulse pro
    Umdrehung) in `config.yaml`. Lies ihn mit `ros2 param get /pet motor.encoder.ppr` aus. Um ihn zu
    messen, zähle die Encoder-Ticks während einer Radumdrehung und teile durch 4 (die Firmware
    multipliziert den PPR wegen der Quadratur-Flanken mit 4). Trage den richtigen PPR und eine
    erreichbare Max RPM ein und lade dann die Sketch-Daten erneut hoch.

    **Scan rutscht bei Geradeausfahrt seitlich weg?** Wenn die Drehung stimmt und die Odometrie
    kalibriert ist, ist der LiDAR gegenüber seinem URDF-Frame verdreht montiert. Addiere den
    Gierwinkel-Versatz (yaw) zum rpy des Laser-Gelenks; bei einem um 180° gedreht montierten LiDAR
    addiere 3.14 rad.

## Deine Karte speichern und alles beenden

1. Klicke in das **untere** Fenster und drücke **Ctrl+C**, um die Fernsteuerung zu beenden.

2. Speichere im selben Fenster die Karte:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Das schreibt `map.pgm` (das Bild) und `map.yaml` (Auflösung und Ursprung) nach `C:\maps`.
    Warte auf `Map saved successfully`.

    ![Speichere die Karte.](yt:7uo4BGxWHCA@4:23.5)

    ![Karte erfolgreich gespeichert.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Drücke **Ctrl+C** im mittleren und im oberen Fenster und warte, bis die Prozesse beendet sind.

    ![Beende alle Prozesse mit Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Gib in jeder Shell `exit` ein und schließe PowerShell.
5. Schalte den Roboter aus.

!!! update "Seit der Videoaufnahme"
    `--rm` verwirft Änderungen im Container (deine Karte ist in `C:\maps` sicher). Um andere
    Änderungen zu behalten, etwa bearbeitete Konfigurationsdateien, committe den laufenden
    Container aus einem anderen PowerShell-Fenster, *bevor* du ihn verlässt:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Committe oder veröffentliche kein Image, das Geheimnisse wie deine WLAN-Zugangsdaten enthält.

## Deine Karte ansehen

1. Öffne den Datei-Explorer und gib `C:\maps` in die Adressleiste ein.

    ![Öffne C:\maps im Datei-Explorer.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm und map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Öffne `map.pgm` in einem Programm, das PGM anzeigen kann: GIMP für Windows
   (https://www.gimp.org/downloads/), wie im Video, oder das schlankere XnView. Weiß ist freie
   Fläche, Schwarz sind Hindernisse, Grau ist unerkundet.

    ![Die Karte in GIMP.](yt:7uo4BGxWHCA@5:12)

3. Wenn die Karte gedreht erscheint, wähle in GIMP **View › Flip & Rotate › Rotate 90°
   counter-clockwise** (oder was eben passt).
   Das dreht nur die Ansicht, nicht die Datei.

    ![Drehe die Ansicht in GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Bearbeite `map.pgm` nicht und speichere sie nicht neu. Der Roboter nutzt sie zusammen mit
    `map.yaml` im nächsten Kapitel.

Eine saubere Karte hat gerade Wände, geschlossene Umrisse und wenige verstreute Punkte. Wenn deine
viel unordentlicher ist, räume auf, fahre langsamer und kartiere noch einmal.

![Eine saubere Karte.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

Als Nächstes: Lass den Roboter anhand dieser Karte selbst fahren.
