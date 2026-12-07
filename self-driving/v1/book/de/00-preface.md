# Über dieses Buch

Diese Schritt-für-Schritt-Anleitung führt dich von einer Tüte voller Teile zu deinem eigenen
LiDAR-Roboter, der deine Wohnung kartiert und selbst zu jedem Punkt fährt, den du auf der Karte
anklickst. Du baust ihn zusammen, kartierst deine Umgebung, programmierst ihn und lässt einen
KI-Assistenten ihn steuern. Das Buch folgt meinem Maker's-Pet-Videokurs, ergänzt die Korrekturen
und Tipps, die ich nach den Videoaufnahmen von anderen Bastlern gesammelt habe, und bringt alles an
einen Ort, den du an deiner Werkbank lesen kannst.


## Was du baust

Der Roboter hat etwa 120 mm Durchmesser. Ein ESP32-Mikrocontroller, programmiert mit der Arduino
IDE, steuert zwei N20-Getriebemotoren mit Encodern und liest einen rotierenden LiDAR-Abstandssensor
aus. Über WLAN spricht der ESP32 mit ROS 2, dem Robot Operating System, das auf deinem PC läuft.
ROS 2 erledigt die schwere Arbeit: Es erstellt Karten, ermittelt, wo der Roboter ist, und plant
einen Weg um Hindernisse herum.

Wenn er fertig ist, kann dein Roboter:

- **Deine Umgebung komplett selbstständig kartieren**, mit SLAM und Frontier-Exploration
- **Selbst fahren**, zu jedem Ort, den du auf der Karte wählst, und dabei Hindernissen ausweichen
- **Von Hand gesteuert werden**, über die Tastatur deines PCs
- **Seine LiDAR-Messwerte** live auf deinem Bildschirm anzeigen
- **In einer 3D-Simulation laufen** und eine virtuelle Welt kartieren und darin navigieren
- **Neu programmiert werden**, in Python oder C++, um sein Verhalten zu ändern oder seine
  Sensordaten zu verarbeiten

![Der fertige Roboter navigiert selbstständig, daneben die Karte, die er live erstellt.](frames/finished_robot_navigating_on_its_own.jpg)

## Was du brauchst

- **Die Roboterteile.** Der Maker's-Pet-Bausatz *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) enthält alles, darunter die Treiberplatine BDC-30P, ein Maker's Pet ESP32-E
  Dev-Kit und einen LDROBOT LD14P LiDAR. Wenn du einen 3D-Drucker hast, kannst du die Kunststoffteile
  selbst drucken; die Druckdateien sind in Anhang D aufgeführt.
- **Sechs AA-Alkalibatterien.**
- **Einen PC** mit Windows 10/11 oder Ubuntu 22.04. Der PC führt das "Gehirn" des Roboters aus,
  ein schnellerer PC sorgt also für flüssigere Kartierung und Navigation.
- **Ein WLAN mit 2.4 GHz**, in das sich Roboter und PC einwählen können. Der ESP32 kann kein 5 GHz.
- **Ein USB-Datenkabel** für den ESP32. Manche Kabel übertragen nur Strom und funktionieren nicht.
- **Einen kleinen Schraubendreher und eine Abisolierzange.**

Robotik-Erfahrung ist nicht nötig.

**Die Hardware ist optional.** Du kannst auch ohne echten Roboter lernen. In Kapitel 6 läuft ein
simulierter Roboter in einer 3D-Welt auf deinem PC: Du steuerst ihn, kartierst einen Raum und
schickst ihn zu Zielen. Die Programme aus Kapitel 7 laufen ebenfalls auf dem simulierten Roboter.
Du brauchst nur den PC.

**Wie lange es dauert.** Wenn du schon einmal einen solchen Bausatz gebaut hast, rechne mit etwa
einer Stunde jeweils für die Software-Einrichtung, den Zusammenbau und die Inbetriebnahme. Beim
ersten Mal plane einen Tag ein.

## Wie dieses Buch aufgebaut ist

| Kapitel | Was du tust | Video |
|---|---|---|
| 1. Den Roboter zusammenbauen | Die mechanischen und elektrischen Teile zusammensetzen | 5 min |
| 2. Die Software auf einem Windows-PC einrichten | Arduino IDE, Firmware, WSL2, Docker und einen X-Server installieren | 7 min |
| 3. Die Firmware hochladen und den Roboter in Betrieb nehmen | Den ESP32 flashen, mit dem WLAN verbinden und Motoren und LiDAR testen | 9 min |
| 4. Deine Umgebung per Fernsteuerung kartieren | Den Roboter per Tastatur steuern und deine erste Karte erstellen | 6 min |
| 5. Den Roboter erkunden und selbst fahren lassen | Autonome Erkundung und Navigation zu Zielen | 6 min |
| 6. In der Simulation üben (ohne Roboter) | Dieselbe Kartierung und Navigation in einem 3D-Simulator, ganz ohne Hardware | 10 min |
| 7. Deinen Roboter programmieren | Zwei Python-Programme (zum nächsten Objekt drehen, folge mir), dann lässt du einen KI-Assistenten steuern | |
| 8. Stattdessen einen Ubuntu-PC verwenden | Kapitel 2 und 3 auf dem Linux-Weg | 13 min |
| Anhang A | Ubuntu in einer virtuellen Maschine unter Windows | 6 min |
| Anhang B | Fehlerbehebung und FAQ | |
| Anhang C | Kurzreferenz: Befehle, LED-Codes und Links | |
| Anhang D | Die Kunststoffteile des Roboters im 3D-Druck herstellen | |

<div class="keep" markdown="1">
Wähle deinen Weg:

- **Windows-PC:** Kapitel 1 → 2 → 3 → 4 → 5.
- **Ubuntu-PC:** Kapitel 1 → 8 → 4 → 5.
- **Noch kein Roboter?** Installiere die PC-Software (Kapitel 2 oder 8, ohne die Arduino-Teile) und
  gehe dann direkt zu Kapitel 6 und 7.
</div>

Jedes Kapitel beginnt mit einem Link zu seinem Video. Die Abbildungen sind Standbilder aus diesem
Video: Wenn ein Schritt auf einem Bild nicht klar wird, kannst du dir diese Stelle im Video ansehen.

<div class="page-break"></div>

## Konventionen

Befehle, die du eingibst, sehen so aus:

```
docker container stop makerspet
```

Befehle, die mit `docker` beginnen, laufen in einem Windows-PowerShell-Fenster (oder einem
Ubuntu-Terminal); Befehle, die mit `ros2` beginnen, laufen in der Linux-Shell der Robotersoftware.
Wie du sie öffnest, zeigt Kapitel 3.

!!! update "Seit der Videoaufnahme"
    Kästen wie dieser kennzeichnen Korrekturen und Ergänzungen, die nach der Veröffentlichung der
    Videos hinzugekommen sind. Wenn Buch und Video sich widersprechen, folge dem Buch.

!!! tip
    Tipps machen einen Schritt leichter oder bewahren dich vor einem häufigen Fehler.

!!! warning
    Warnungen schützen deinen Roboter, deine Batterien oder deinen PC. Bitte überspringe sie nicht.

## Softwareversionen

Diese Ausgabe wurde für die Kaia.ai-Firmware 0.8.0 (ROS 2 Iron), das ESP32-Board-Paket für Arduino
2.0.17 und das Docker-Image `kaiaai/kaiaai:iron` geschrieben. Es gibt auch ein Image für ROS 2
Jazzy, `kaiaai/kaiaai:jazzy`; siehe Kapitel 8.

<div class="page-break"></div>

## Open Source und wo du Hilfe bekommst

Alles in diesem Projekt ist Open Source. Die Robotersoftware steht unter der Apache-2.0-Lizenz, du
kannst sie also gern forken und verändern; bitte behalte dabei einen Hinweis auf die Quelle bei.

Wenn du nicht weiterkommst, schau zuerst in Anhang B. Wenn dein Problem dort nicht behandelt wird,
frag im Support-Forum unter
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) oder auf
dem [Discord-Server von Maker's Pet](https://discord.gg/3y2JKz5T25). Aktuelle Bauhinweise findest
du immer unter
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Viel Spaß beim Bauen!
