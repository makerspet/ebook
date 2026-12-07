# 1. Den Roboter zusammenbauen

Video (auf Englisch): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Du verdrahtest die Motoren mit der Treiberplatine BDC-30P, baust das Chassis zusammen, setzt ESP32,
Batterien und LiDAR ein und verbindest den ESP32 mit deinem Computer. Software brauchst du dafür noch
nicht. Wenn du die Schritte kennst, dauert der Zusammenbau etwa eine Stunde; beim ersten Mal plane
mehr Zeit ein.

![Der fertige Roboter: ESP32, N20-Motoren und LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    Das Video zeigt die Anleitung vom Februar 2025. Die Kästen "Seit der Videoaufnahme" ergänzen
    spätere Korrekturen aus der Anleitung zu Inbetriebnahme und Fehlerbehebung
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Was im Bausatz ist und welches Werkzeug du brauchst

Leg alles bereit, bevor du anfängst:

- **Grundplatte** (rund, weiß).
- **Platinen-Abstandshalter** (4) und **LiDAR-Abstandshalter** (4).
- **Stützrollenhalter** (2), die **Stützrolle** und ihre **Metallachse**.
- **Motorklemmen** (2) und zwei **N20-Getriebemotoren mit Encodern**.
- **Räder** (2) und **Reifen** (2).
- **Motorkabel** (2): an einem Ende ein Stecker, am anderen lose Litzen.
- **Treiberplatine BDC-30P** (Open Source).
- **Maker's Pet ESP32-E Dev-Kit-Modul mit 30 Pins**, kompatibel mit dem originalen 30-poligen ESP32 DOIT DevKit v1.
- **LDROBOT LD14P LiDAR** und sein **Adapterkabel**.
- **LiDAR-Ring** (der weiße Ring, der den LiDAR hält).
- **Batteriehalter** für 6 AA-Batterien.
- **M3-Schrauben** in zwei Ausführungen: *Senkkopfschrauben* (flacher Kopf) kommen an die Unterseite
  der Grundplatte; *Linsenkopfschrauben mit Innensechskant* (runder Kopf) überall sonst hin.

Werkzeug:

- Ein Kreuzschlitz-Schraubendreher für die Senkkopfschrauben und die Schraubklemmen (ein Akkuschrauber ist optional).
- Ein Inbusschlüssel oder Sechskant-Bit für die Linsenkopfschrauben.
- Eine Abisolierzange.
- Ein USB-Kabel für den ESP32.

![Der Bausatz, ausgelegt.](yt:6GtjAB19GP8@0:16)

!!! tip "Die Teile selbst drucken"
    Die Kunststoffteile sind Open Source. Anhang D listet die Druckdateien und die eine
    Slicer-Einstellung auf, auf die es ankommt.

## Die Motorkabel an die Platine anschließen

Verdrahte zuerst die Schraubklemmen, solange du die Platine noch lose in der Hand hältst.

1. Schraube alle Klemmen der Platine ganz auf.

![Alle Klemmen ganz aufschrauben.](frames/open_up_all_terminals.jpg)

2. Isoliere 8–10 mm einer Motorlitze ab.
3. Biege die blanken Drähte über die Isolierung zurück. Das dickere Ende hält besser.
4. Stecke die Litze mit den blanken Drähten nach **oben** ein und ziehe die Schraube fest.

<div class="pair" markdown="1">
![Die Litze mit dem Metall nach oben einstecken.](yt:6GtjAB19GP8@0:31)
![Die Klemmschraube festziehen.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Schließe die übrigen Litzen genauso an, ein Motorkabel pro Motor-Klemmleiste. Zieh leicht an jeder Litze, um zu prüfen, ob sie hält.

<div class="keep" markdown="1">
Beide Motor-Klemmleisten haben dieselbe Reihenfolge:

| Klemme | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Litzenfarbe | rot | weiß | blau | grün | gelb | schwarz |
</div>

!!! note
    Das sind die Farben der aktuell ausgelieferten Kabel. Nachgelieferte Kabel können abweichen;
    dann richte dich nach der Pin-Reihenfolge am Stecker und der Beschriftung der Klemmen auf der Platine.

![Beide Motorkabel angeschlossen.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Eine lockere Schraubklemme ist die häufigste Ursache für einen Motor, der "nicht geht", oft weil
    das abisolierte Ende zu kurz ist. Im Zweifel isoliere mehr als 8–10 mm ab (siehe
    [Fehlerbehebung](#troubleshooting-tips)).

## Das Chassis aufbauen

### Abstandshalter

1. Befestige die vier **Platinen-Abstandshalter**, die kürzeren, mit **M3-Senkkopfschrauben** an der Grundplatte. Richte die
   Lasche jedes Abstandshalters wie gezeigt aus: Fasse Abstandshalter und Lasche mit der Hand und dreh ihn vorsichtig in Position.

<div class="pair" markdown="1">
![Die Platinen-Abstandshalter befestigen.](frames/attach_board_posts_process.jpg)
![Alle vier Platinen-Abstandshalter montiert.](frames/attach_board_posts_result.jpg)
</div>

2. Befestige die vier längeren **LiDAR-Abstandshalter** genauso, ausgerichtet wie gezeigt.

<div class="pair" markdown="1">
![Die LiDAR-Abstandshalter befestigen.](frames/attach_lidar_posts_process.jpg)
![Platinen- und LiDAR-Abstandshalter montiert, ausgerichtet wie gezeigt.](frames/attach_lidar_posts_result.jpg)
</div>

### Stützrolle

1. Befestige die beiden **Stützrollenhalter** mit **M3-Linsenkopfschrauben** hinten an der Grundplatte, noch leicht locker.

<div class="pair" markdown="1">
![Die Stützrollenhalter befestigen.](frames/attach_caster_mounts_process.jpg)
![Stützrollenhalter montiert.](frames/attach_caster_mounts_result.jpg)
</div>

2. Schiebe die Metallachse durch die Stützrolle.
3. Setze die Achsenenden in die beiden Stützrollenhalter.
4. Ziehe die Schrauben der Stützrollenhalter fest.
5. Drücke die Rolle auf den Tisch und roll die Grundplatte hin und her, bis sie sich frei dreht.

<div class="pair" markdown="1">
![Die Achse durch die Rolle schieben.](frames/insert_roller_shaft_process.jpg)
![Die Achsenenden in die Stützrollenhalter setzen.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Stützrolle montiert, Ansicht von unten.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Die Schrauben der Stützrollenhalter festziehen.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Die Grundplatte rollen, damit die Rolle leichtgängig wird.](frames/loosen_the_roller_process.jpg)
![Abstandshalter und Stützrolle montiert, Ansicht von oben.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motoren

1. Stecke jeden Motor in seine Klemme, die Vorderseite bündig mit der Klemme.
2. Befestige jeden Motor mit **drei M3-Senkkopfschrauben** an der Grundplatte, die Wellen zeigen nach außen.
3. Nicht zu fest anziehen; das kann die Kunststoff-Grundplatte verbiegen.

<div class="pair" markdown="1">
![Den Motor in die Motorklemme stecken.](yt:6GtjAB19GP8@1:42)
![Den Motor an die Grundplatte schrauben; nicht zu fest anziehen.](yt:6GtjAB19GP8@2:05)
</div>

![Beide Motoren montiert, Wellen nach außen.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Seit der Videoaufnahme"
    Prüfe, dass keine Lasche eines Platinen-Abstandshalters einen Motor berührt. Ein Abstandshalter,
    der auf einen Motor drückt, kann ihn blockieren, und ein blockierter Motor kann unter Strom
    durchbrennen. Falls doch, dreh den Abstandshalter so, dass die Lasche wegzeigt.

![Achte darauf, dass die Lasche des Platinen-Abstandshalters den Motor nicht berührt.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Seit der Videoaufnahme"
    Verbogener Kunststoff, auch die Grundplatte, kann an den Motorzahnrädern oder der Encoderscheibe
    schleifen, den Motor blockieren und ihn durchbrennen lassen. Zieh die Motorschrauben nur so weit
    an, bis sie fest sitzen.

### Räder

1. Achte darauf, dass jedes Rad frei von Schmutz ist.
2. Drücke einen Reifen rundherum in die Rille jedes Rades.

<div class="pair" markdown="1">
![Den Reifen auf das Rad ziehen.](frames/attach_tire_process.jpg)
![Den Reifen mit den Fingern in die Rille drücken.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Suche die Abflachung an der Motorwelle und die passende Abflachung in der Radnabe.

<div class="pair" markdown="1">
![Die Abflachung an der Motorwelle.](frames/motor_shaft_flat_being_pointed_out.jpg)
![Die Abflachung in der Radnabe.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Richte die Abflachungen aufeinander aus und drücke das Rad mit beiden Händen ganz auf die Welle.
5. Dreh jedes Rad von Hand, um zu prüfen, dass es nicht schleift.

![Das Rad mit beiden Händen ganz auf die Welle drücken. Prüfen, ob es sich frei dreht.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Seit der Videoaufnahme"
    Sand oder Kunststoffspäne im Getriebe können die Zahnräder blockieren und den Motor durchbrennen
    lassen. Deshalb reinigst du Räder und Naben vorher.

## Die Platine montieren

1. Richte den Stecker jedes Motorkabels auf die Buchse hinten am Motor aus und drücke ihn vorsichtig hinein. Wenn er nicht hineingeht, prüfe die Ausrichtung, statt Gewalt anzuwenden.

<div class="pair" markdown="1">
![Den Stecker auf die Buchse des Motors ausrichten.](frames/align_plug_with_the_motors_receptacle.jpg)
![Den Stecker vorsichtig hineindrücken.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Führe die Kabel unter der Platine entlang und biege die Litzen an den Motorsteckern vorsichtig nach unten.

![Die Kabel unter der Platine entlangführen. Die Litzen an den Motorsteckern vorsichtig nach unten biegen.](yt:6GtjAB19GP8@2:50)

3. Befestige die Platine mit **vier M3-Linsenkopfschrauben** an den Abstandshaltern.

![Die Platine an den Abstandshaltern befestigen.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Prüfe vor dem Einstecken jedes Kabels die Buchse des Motors: Ihr Kunststoffgehäuse kann nach
    oben von den Pins rutschen. Siehe [Fehlerbehebung](#troubleshooting-tips).

## Die Batterien anschließen

1. Schließe die Litzen des Batteriehalters an die Schraubklemme `+BAT`, `GND`, `ExtVmot` an: Rot an `+BAT`, Schwarz an `GND`.
2. Prüfe die Polarität, **bevor** du einschaltest. Vertauschte Polarität zerstört die Platine.
3. Diesmal biegst du die abisolierten Drähte **nicht** zurück, sondern steckst sie gerade ein.

![Batterielitzen in der Schraubklemme: Rot an +BAT, Schwarz an GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Das ESP32-Modul einsetzen

Stecke das **Maker's Pet ESP32-E Dev-Kit-Modul mit 30 Pins** in den Sockel der Platine, die
USB-Buchse in Richtung der **Batterie-Schraubklemmen**. Prüfe das, bevor du es ganz hineindrückst:
Falsch herum liegt es an den falschen Versorgungspins.

![Das ESP32-Modul einsetzen. Die Ausrichtung prüfen.](frames/check_the_module_orientation.jpg)

!!! note
    Ich teste und unterstütze den Bausatz mit dem Maker's Pet ESP32-E, der mit dem originalen
    30-poligen ESP32 DOIT DevKit v1 kompatibel ist. Klone anderer Hersteller funktionieren
    vielleicht, werden aber nicht unterstützt.

## Den LiDAR vorbereiten

1. Befestige den **LiDAR-Ring** mit **drei M3-Linsenkopfschrauben** am LiDAR, ohne Spalt.

<div class="pair" markdown="1">
![Den LiDAR-Ring befestigen.](frames/attach_lidar_skirt.jpg)
![Kein Spalt zwischen Ring und LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Batterien

1. Achte darauf, dass der Ein/Aus-Schalter der Platine auf **OFF** steht.
2. Lege 6 × AA-Batterien in den Halter und setze ihn wie gezeigt auf die Grundplatte.

<div class="pair" markdown="1">
![Achte darauf, dass der Ein/Aus-Schalter auf OFF steht.](frames/make_sure_power_switch_is_off.jpg)
![Den Batteriehalter einsetzen.](frames/place_the_battery.jpg)
</div>

!!! update "Seit der Videoaufnahme: Umbau auf 18650-Akkuhalter"
    Die BDC-30P ist für **nicht wiederaufladbare Alkali**-Batterien (6 × AA) ausgelegt und hat keine
    Schutzschaltung für Akkus, die bei falschem Umgang gefährlich sein können. **Die Verwendung von
    Akkus erfolgt auf eigene Gefahr.**

    Wenn du trotzdem einen Halter für zwei 18650-Zellen verwendest (er passt auf die 120-mm-Grundplatte):

    - Verwende nur **geschützte** Zellen (Schutz vor Kurzschluss, Überstrom, Überladung und Tiefentladung), **in Reihe** geschaltet.
    - Lade die Zellen außerhalb des Halters in deinem eigenen Ladegerät.
    - Wähle Zellen, die für etwa 3 A Dauer- und 5 A Spitzenstrom ausgelegt sind.
    - Montiere die hinteren Abstandshalter in den **äußeren freien Löchern** der Grundplatte.
    - Montiere den Batteriehalter-Anschlag hinter dem Akku in den beiden freien Löchern, mit zwei M3-Senkkopfschrauben.
    - Verwende den **breiteren LiDAR-Ring**, der zu den neuen Positionen der hinteren Abstandshalter passt.

![Der Umbau auf 18650-Akkuhalter.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Den LiDAR anschließen

1. Schließe die Litzen des LiDAR-Adapterkabels an die Stiftleiste `LIDAR` der Platine an:

    | Pin | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Litzenfarbe | schwarz | gelb | rot | grün |

    Nachgelieferte Kabel können andere Farben haben; richte dich nach der Pin-Beschriftung.

![Die LiDAR-Litzen an die Platine anschließen.](frames/connect_lidar_wires.jpg)

2. Richte den Stecker auf die Buchse des LiDAR aus und drücke ihn vorsichtig hinein, bis er einrastet.
3. Lege die Litzen ordentlich zusammen und setze den LiDAR auf den Roboter.

<div class="pair" markdown="1">
![Den Stecker ausrichten und vorsichtig hineindrücken, bis er einrastet.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Die Litzen zusammenlegen und den LiDAR aufsetzen.](frames/fold_wires_and_place_lidar.jpg)
</div>

Befestige den LiDAR erst nach dem Hochladen der Firmware.


## Mit dem Computer verbinden

Leg den LiDAR vorsichtig neben den Roboter auf den Tisch, weiter mit der Platine verbunden, damit du
an die USB-Buchse des ESP32-E kommst. Verbinde den ESP32 per USB-Kabel mit deinem Computer. Der
Roboter ist bereit zum Hochladen der Firmware.

![Bereit zum Hochladen der Firmware!](yt:6GtjAB19GP8@4:32)

!!! tip
    Wenn dein Computer den ESP32 nicht erkennt, probiere ein anderes USB-Kabel. Manche übertragen nur Strom.

## Tipps zur Fehlerbehebung {: #troubleshooting-tips }

**Eine Schraubklemme hat keinen Kontakt.** Meist ist das abisolierte Ende zu kurz. Isoliere noch
mehr ab als im Video.

![Die Litzen noch länger abisolieren als gezeigt.](frames/even_longer_than_shown.jpg)

**Eine Schraube hält nicht im Kunststoff.** Zu festes Anziehen hat das Gewinde zerstört. Drücke
einen kleinen Holzspan ins Loch und dreh die Schraube wieder ein.

![Einen Holzspan einsetzen, um das Gewinde zu reparieren.](frames/insert_a_splinter_to_fix_thread.jpg)

**Das Gehäuse der Motorbuchse ist nach oben gerutscht.** Das Kunststoffgehäuse kann nach oben von
den Pins der Buchse rutschen. Drücke es ganz zurück, bevor du das Kabel einsteckst.

![Das Buchsengehäuse ist ganz nach oben gerutscht; drück es wieder nach unten.](frames/slide_connector_housing_up_fully.jpg)

**Ein Motor läuft, der andere nicht.** Vertausche die Anschlüsse der beiden Motoren. Wandert das
Problem auf die andere Seite, liegt es am Motor (oder seinem Kabel); bleibt es, prüfe die
Schraubklemmen dieser Seite.

![Die Anschlüsse der beiden Motoren vertauschen.](frames/swap_two_motors_connections.jpg)

**Prüfe die grünen Encoder-LEDs.** Bei eingeschalteter Batterie sollte auf der Encoderplatine jedes
Motors eine grüne LED leuchten. Ist eine aus, hat dieser Encoder keinen Strom: Prüfe Batterie,
Schalter und die Verbindungen Motor–Kabel und Kabel–Platine.

![Die Encoder-LEDs der Motoren prüfen.](frames/check_motor_encoder_lights.jpg)

!!! update "Seit der Videoaufnahme: weitere Motor-Checks aus der Anleitung"
    - Keine **Lasche eines Platinen-Abstandshalters berührt einen Motor** (siehe *Motoren*).
    - Der **Ein/Aus-Schalter steht auf ON**, die Batterie ist angeschlossen und nicht leer. Die Power-LED des ESP32 sollte leuchten.
    - Die Motorlitzen stecken in den **richtigen Schraubklemmen**, keine ist gebrochen oder locker.
    - **Kein Schmutz im Getriebe**; er kann die Zahnräder blockieren und den Motor durchbrennen lassen.
    - **Motorschrauben nicht zu fest angezogen**; verbogener Kunststoff kann an den Zahnrädern oder der Encoderscheibe hängen bleiben.
    - Dreh vorsichtig am Magneten, um die Kernwelle des Motors zu drehen. Sie sollte sich frei drehen; wenn nicht, klemmt eventuell der Motor oder sein Getriebe.
    - Die Encodersensoren können verbogen sein und das Encoderrad berühren. Biege sie vorsichtig zurück und prüfe, ob sich der Encodermagnet frei dreht.
    - Kein Kabel schleift am Encodermagneten eines Motors.

    Checks, für die Firmware und ROS2 laufen müssen, etwa ein Motor, der sich nur mit voller
    Geschwindigkeit oder nur in eine Richtung dreht, stehen im Kapitel zur Inbetriebnahme.

!!! update "Seit der Videoaufnahme: Batterie angeschlossen, aber kein Strom"
    - Prüfe den Ein/Aus-Schalter der Platine.
    - Prüfe, ob die Batterielitzen in den richtigen Klemmen stecken und guten Kontakt haben; miss die Spannung an der Stromklemme der Platine.
    - Prüfe die **Polarität**. Vertauschte Polarität zerstört die Platine.
    - Prüfe, ob die Batterien im Halter guten Kontakt haben (bewege straff sitzende etwas hin und her), und miss jede einzeln.

Als Nächstes richtest du die Software ein und lädst die Firmware hoch.

![Der fertige Roboter. Viel Spaß beim Bauen!](frames/the_finished_robot.jpg)
