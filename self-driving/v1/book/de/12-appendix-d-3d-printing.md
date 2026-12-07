# Anhang D. Die Roboterteile im 3D-Druck herstellen

Die Kunststoffteile des Roboters sind Open Source. Wenn du einen 3D-Drucker hast, kannst du sie
drucken, statt sie zu kaufen. Elektronik, Motoren und Schrauben kommen weiterhin aus dem Bausatz
oder aus eigenen Quellen.

## Die Dateien besorgen

Lade die Dateien aus dem Abschnitt "Download Files for 3D Printing" der Bauanleitung unter
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/) herunter. Diese
Seite hat immer die neuesten Versionen:

- **3MF-Dateien** für die Grundplatte, die LiDAR-Ringe, die LiDAR-Abstandshalter, die
  Platinen-Abstandshalter, die Stützrolle, die Stützrollenhalter und den Anschlag für den
  2S-Batteriehalter
- **3MF-Dateien** für die Räder
- **3MF-Dateien** für die Motorklemmen
- Das vollständige **Autodesk Fusion 360**-Modell (`.f3d`), falls du das Design ändern möchtest

Die Grundplatte ist für das Maker's Pet ESP32-E Dev-Kit-Modul ausgelegt.

## Filament

Drucke die Teile aus **PETG**. PLA geht auch, wird aber schon bei deutlich niedrigerer Temperatur
weich: Ein PLA-Roboter, der in der Sonne oder in einem heißen Auto liegt, kann sich verziehen oder
schmelzen.

## Slicer-Einstellungen

Stelle in deinem Slicer für die **Stützrolle** und die **Räder** die **Seam Position**
(Nahtposition) auf **Random**. Mit ausgerichteter Naht klopft die Stützrolle beim Rollen rhythmisch,
und die Räder lassen den Roboter leicht wackeln.

## Teile, die du nicht druckst

Aus der Bausatz-Liste in Kapitel 1 werden diese Teile nicht gedruckt:

- Treiberplatine BDC-30P und das 30-polige Maker's Pet ESP32-E Dev-Kit-Modul
- LDROBOT LD14P LiDAR und sein Adapterkabel
- Zwei N20-Getriebemotoren mit Encodern und zwei Motorkabel
- Zwei Reifen und die Metallachse der Stützrolle
- Batteriehalter für 6 AA-Batterien
- M3-Schrauben: Senkkopf und Linsenkopf mit Innensechskant

## Optional: Umbau auf 18650-Akkuhalter

Der 2×18650-Umbau nutzt zwei gedruckte Teile aus demselben Dateisatz: den
**Batteriehalter-Anschlag** und den **breiteren LiDAR-Ring**. Kapitel 1 zeigt den Zusammenbau,
mit den Sicherheitswarnungen für wiederaufladbare Zellen.
