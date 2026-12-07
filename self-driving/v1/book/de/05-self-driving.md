# 5. Den Roboter erkunden und selbst fahren lassen

Video (auf Englisch): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Jetzt fährt dein Roboter selbst. Zuerst erkundet er deine Umgebung und erstellt eine Karte. Dann
speicherst du die Karte und klickst in RViz auf einen beliebigen Punkt; der Roboter plant einen Weg,
fährt dorthin und umfährt dabei Hindernisse.

Dein Roboter sollte zusammengebaut, in Betrieb genommen und mit dem WLAN und deinem PC verbunden
sein. Kapitel 4 hilft: Es verwendet dasselbe Docker-Image, dieselben Terminals und RViz. Plane etwa
30 Minuten ein, die meiste Zeit schaust du dem Roboter beim Erkunden zu.

![Der Roboter fährt selbst unter einen Stuhl; RViz zeigt die Karte und den geplanten Weg.](yt:RCPUQmvS37Q@0:14)

## Deine Umgebung vorbereiten

Der LiDAR sieht Hindernisse nur in einer waagerechten Ebene auf Sensorhöhe; alles, was niedriger
ist, ist unsichtbar. Außerdem bleibt der Roboter auf dicken Teppichen und hohen Schwellen hängen.

1. Entferne niedrige Gegenstände oder schirme sie mit Karton ab, damit der LiDAR sie sehen kann.
2. Entferne dicke Teppiche und hohe Schwellen oder sperre sie ab.

![Schirme niedrige Hindernisse mit Karton ab oder entferne sie.](yt:81-9q7QfkHs@0:44)

![Entferne dicke Teppiche.](yt:81-9q7QfkHs@0:46)

!!! update "Seit der Videoaufnahme"
    Bereite außerdem Folgendes vor:

    - Schirme Gegenstände, die der LiDAR nicht erkennen kann, ab (zum Beispiel mit Karton):
      schwarze (nicht reflektierende), durchsichtige, zu niedrige für die Laserebene, zu kleine
      (etwa feines, lückenhaftes Gitter), Spiegel und stark reflektierende Gegenstände sowie
      Gegenstände in hellem Nahinfrarotlicht (Sonnenlicht, Glühbirnen).
    - Der Roboter kommt nicht über dicke Teppiche oder Schwellen, die höher als etwa 5 mm (1/5″)
      sind.
    - Halte die Umgebung während der Kartierung unverändert; öffne oder schließe zum Beispiel keine
      Türen.
    - Räume auf und lass viel Platz zwischen den Hindernissen.
    - Sperre schräge Rampen ab: Sie kippen die Laserebene des LiDAR und verderben die Karte.

## Die Robotersoftware starten

Du verwendest drei Befehlsfenster: eines für den Docker-Container und die Verbindung zum Roboter,
eines für Kartierung und Navigation und eines für die Erkundung und das Speichern der Karte.

1. Öffne Windows PowerShell, klicke in das Fenster und drücke **Alt+Shift+-**, um es waagerecht zu
   teilen. Wiederhole das, bis du drei Teilfenster hast: oben, Mitte und unten.

2. Starte im oberen Fenster das Docker-Image:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` gibt `c:\maps` auf deinem PC für den Container frei, damit deine
   gespeicherte Karte erhalten bleibt, wenn der Container beendet wird.

![Starte das Docker-Image im oberen Fenster.](yt:81-9q7QfkHs@1:16)

!!! tip
    Starte zuerst den X-Server: Starte **XLaunch** vom Desktop mit der Display-Nummer `0`
    (Kapitel 2). Ohne ihn kann RViz sein Fenster nicht öffnen.

!!! update "Seit der Videoaufnahme"
    Neben `kaiaai/kaiaai:iron` gibt es auch ein Image für ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`.
    Um es zu verwenden, ändere den Tag am Ende des Befehls.

3. Klicke mit gedrückter Ctrl-Taste auf den Hilfe-Link `https://github.com/kaiaai/kaiaai`, den der
   Container ausgibt. Alle Befehle dieses Kapitels findest du dort unter **Command cheat sheets**,
   bereit zum Kopieren und Einfügen.

![Klicke mit gedrückter Ctrl-Taste auf den Hilfe-Link, um die Befehlsreferenz zu öffnen.](yt:81-9q7QfkHs@1:24)

4. Öffne in jedem der beiden anderen Fenster eine Bash-Shell im Container:

    ```
    docker exec -it makerspet bash
    ```

![Öffne eine Bash-Shell im mittleren und im unteren Fenster.](yt:81-9q7QfkHs@1:30)

## Mit deinem Roboter verbinden

1. Starte im oberen Fenster die Kommunikation mit deinem Roboter:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Starte die Roboterkommunikation im oberen Fenster.](yt:81-9q7QfkHs@1:48)

2. Schalte deinen Roboter ein und stelle ihn auf den Boden. Sobald er sich mit dem WLAN und deinem
   PC verbunden hat, zeigt das obere Fenster seine Meldungen an.

![Der Roboter ist verbunden: Das obere Fenster zeigt seine Meldungen.](yt:81-9q7QfkHs@2:02)

## Den Roboter erkunden und eine Karte erstellen lassen

1. Starte im mittleren Fenster Kartierung, Navigation und Visualisierung. `slam:=True` erstellt
   während der Navigation eine neue Karte (SLAM: simultane Lokalisierung und Kartierung):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Starte Kartierung und Navigation im mittleren Fenster.](yt:81-9q7QfkHs@2:14)

2. RViz öffnet sich mit dem Anfang der Karte und dem Panel **Navigation 2** auf der linken Seite.

![RViz mit dem Anfang der Karte und dem Panel Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Starte im unteren Fenster die Erkundung:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Starte die Erkundung im unteren Fenster.](yt:81-9q7QfkHs@2:34)

4. Sieh deinem Roboter beim Erkunden zu. Die Software schickt ihn immer wieder zu *Frontiers*, den
   Grenzen zwischen kartierten und unbekannten Bereichen, bis nichts mehr zu erkunden ist.

![Die Karte wächst, während der Roboter erkundet.](yt:81-9q7QfkHs@2:52)

5. Wenn keine Frontiers mehr übrig sind, kehrt der Roboter zu seinem Startpunkt zurück und das
   untere Fenster meldet `All frontiers traversed/tried out, stopping.`

![Erkundung abgeschlossen: Die Karte ist fertig.](yt:81-9q7QfkHs@2:56)

## Die Karte speichern

1. Drücke Ctrl-C im unteren Fenster, um die Erkundung zu beenden.

2. Speichere im selben Fenster die Karte:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Achte auf `Map saved successfully`. Die Karte besteht aus zwei Dateien, `/root/maps/map.pgm`
   (das Bild) und `/root/maps/map.yaml` (ihre Einstellungen), die auch in `c:\maps` auf deinem PC
   liegen.

![Der Map Saver meldet Erfolg.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Den Roboter zu einem Ziel schicken

Die Navigation läuft weiter mit deiner neuen Karte, du kannst den Roboter also sofort losschicken.

1. Klicke in der RViz-Werkzeugleiste auf **Nav2 Goal**.

![Klicke auf Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Klicke auf die Stelle der Karte, zu der der Roboter fahren soll, und halte die Maustaste
   gedrückt.
3. Ziehe, um die Richtung festzulegen, in die er bei der Ankunft schauen soll (der grüne Pfeil).
4. Lass los und sieh zu, wie dein Roboter selbst fährt.

<div class="pair" markdown="1">
![Klicke auf das Ziel und halte die Maustaste gedrückt.](yt:81-9q7QfkHs@3:26)
![Ziehe, um die Ausrichtung festzulegen, dann lass los.](yt:81-9q7QfkHs@3:28)
</div>

![Der Roboter folgt dem geplanten Weg (der dünnen Linie) zum Ziel.](yt:81-9q7QfkHs@3:30)

5. Probiere noch ein paar weitere Ziele aus.

## Mit der gespeicherten Karte selbst fahren

Beim nächsten Mal überspringst du die Erkundung und lädst die gespeicherte Karte.

1. Drücke Ctrl-C im mittleren Fenster, um Kartierung und Navigation zu beenden.

2. Starte im mittleren Fenster die Navigation mit deiner gespeicherten Karte:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Starte die Navigation mit der gespeicherten Karte.](yt:81-9q7QfkHs@4:06)

3. RViz zeigt die gespeicherte Karte. Der Roboter weiß noch nicht, wo er ist, deshalb zeigt das
   Panel **Navigation 2** `unknown` an.

4. Klicke in der Werkzeugleiste auf **2D Pose Estimate**.

![Klicke auf 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Klicke auf die *aktuelle* Position des Roboters auf der Karte, halte die Maustaste gedrückt,
   ziehe in die Richtung, in die er schaut, und lass los.

![Klicke auf die Position des Roboters und ziehe passend zu seiner Ausrichtung.](yt:81-9q7QfkHs@4:28)

6. Eine Wolke grüner Pfeile erscheint: die Vermutungen des Roboters über seine Position. Sie zieht
   sich zusammen, während der Roboter fährt und LiDAR-Messwerte mit der Karte abgleicht. Der
   Roboter ist bereit.

![Die grüne Partikelwolke zeigt die geschätzte Position.](yt:81-9q7QfkHs@4:32)

7. Lege wie zuvor mit **Nav2 Goal** ein Ziel fest.

8. Das Panel **Navigation 2** zeigt, ob Navigation und Lokalisierung `active` sind, außerdem die
   voraussichtliche Ankunftszeit, die Restdistanz, die bisherige Dauer und die Anzahl der
   Recoveries (Wiederherstellungsversuche).

![Das Panel Navigation 2 zeigt den Navigationsstatus.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Alles beenden

1. Drücke Ctrl-C in jedem Fenster.

2. Gib im oberen Fenster `exit` ein, um den Docker-Container zu beenden. Er wurde mit `--rm`
   gestartet und wird deshalb entfernt; deine Karte ist in `c:\maps` sicher.

3. Schließe PowerShell.

## Wenn die Navigation scheitert: Fehler "Goal Failed"

**Goal Failed** bedeutet, dass der Roboter keinen sicheren Weg zu deinem Ziel gefunden hat. Meist
stehen Hindernisse zu dicht beieinander. Der Roboter braucht viel Platz um sich herum: Führt der Weg
zu nah an einem Hindernis vorbei, auch ohne es zu berühren, verweigert der Roboter die Fahrt.

So behebst du das:

- Erstelle eine saubere Karte. Wenn sie schief oder unordentlich ist, kartiere noch einmal und fahre
  dabei langsam.
- Entferne Hindernisse.
- Lass viel Platz zwischen den übrigen.

![Eine schöne, saubere Karte.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    Die Navigation scheitert auch, wenn dein PC zu langsam ist. Achte auf Fehler wie
    `Transform data too old when converting from odom to map`: Die Verarbeitung der Odometrie hat zu
    lange gedauert. Schließe andere rechenintensive Programme oder verwende einen schnelleren PC.

## Die Navigation abstimmen

Um Kartierung und Navigation abzustimmen, bearbeite `navigation.yaml`. Im Container liegt die Datei
hier:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

Das Abstimmen erfordert Ausprobieren; suche nach "ROS2 Nav2 tuning", um Tutorials zu finden. Diese
Einstellungen wirst du am ehesten ändern:

- **Geschwindigkeit.** Die Geschwindigkeit im autonomen Betrieb legt der Nav2-Controller fest,
  nicht die Fernsteuerung. In `controller_server` unter `FollowPath`:
  - `max_vel_x`: Höchstgeschwindigkeit vorwärts in m/s (Standard 0.22). Erhöhe sie schrittweise,
    zum Beispiel auf 0.30, und setze `max_speed_xy` auf denselben Wert.
  - `max_vel_theta`: höchste Drehgeschwindigkeit in rad/s (Standard 1.0).
  - `acc_lim_x` und `acc_lim_theta`: optional, um die Zielgeschwindigkeit schneller zu erreichen.
- **Inflation radius (Sicherheitsabstand).** Wie viel Abstand der Roboter zu Hindernissen hält.
  Größer ist sicherer, führt in engen Räumen aber zu mehr "Goal Failed"-Fehlern.

!!! warning
    Halte `max_vel_x` deutlich unter 0.4 m/s, der mechanischen Grenze des Antriebs (Motor mit
    200 RPM, auf 90 % abgeregelt). Eine höhere Geschwindigkeit lässt dem Planer außerdem weniger
    Zeit zum Reagieren; erhöhe die Werte also in kleinen Schritten und teste jede Änderung.

Starte die Navigation neu (Ctrl-C, dann erneut starten), damit die Änderungen wirksam werden. Der
`--rm`-Container verliert deine Änderungen, wenn er beendet wird; um sie zu behalten, committe ihn
vor dem Beenden aus einem Windows-Befehlsfenster in dein Image:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Hast du bessere Werte als die Standardwerte in `navigation.yaml` gefunden? Teile sie bitte im
    Support-Forum von Maker's Pet.

!!! note "Mehr als einen Roboter betreiben"
    Starte einen Docker-Container pro Roboter, jeden mit eigenem `--name` und eigenem UDP-Port auf
    dem Host, und trage in der WLAN-Konfiguration jedes Roboters seinen Port ein. Zum Beispiel
    (übrige Optionen wie oben):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Öffne dann eine Shell mit `docker exec -it makerspet1 bash` oder `docker exec -it makerspet2 bash`.
