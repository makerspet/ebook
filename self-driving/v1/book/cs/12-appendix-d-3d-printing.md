# Příloha D. Vytiskněte díly robota na 3D tiskárně

Plastové díly robota jsou open source. Pokud máte 3D tiskárnu, můžete si je místo koupě vytisknout.
Elektroniku, motory a spojovací materiál dál získáte ze stavebnice nebo z vlastních zdrojů.

## Stažení souborů

Soubory si stáhněte ze sekce „Download Files for 3D Printing“ návodu ke stavbě na
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Na této stránce
jsou vždy nejnovější verze:

- **Soubory 3MF** pro základnu, límce LiDARu, sloupky LiDARu, distanční sloupky desky, opěrný
  váleček, držáky válečku a zarážku držáku článků 2S
- **Soubory 3MF** pro kola
- **Soubory 3MF** pro příchytky motorů
- Kompletní model **Autodesk Fusion 360** (`.f3d`), pokud chcete návrh upravit

Základna je určena pro vývojový modul Maker's Pet ESP32-E.

## Filament

Tiskněte díly z **PETG**. PLA funguje také, ale měkne při mnohem nižší teplotě: robot z PLA
ponechaný na slunci nebo v rozpáleném autě se může zdeformovat nebo roztavit.

## Nastavení sliceru

Pro **opěrný váleček** a **kola** nastavte ve sliceru **Seam Position** (poloha švu) na **Random**.
Se zarovnaným švem váleček při jízdě rytmicky klepe a kola robota mírně rozkývávají.

## Díly, které se netisknou

Z obsahu stavebnice v kapitole 1 se netisknou tyto položky:

- Řídicí deska BDC-30P a vývojový modul Maker's Pet ESP32-E se 30 piny
- LiDAR LDROBOT LD14P a jeho propojovací kabel
- Dva motory N20 s převodovkou a enkodéry a dva kabely motorů
- Dvě pneumatiky a kovová osička válečku
- Bateriové pouzdro na 6 baterií AA
- Šrouby M3: se zápustnou hlavou a s půlkulatou hlavou s vnitřním šestihranem

## Volitelně: úprava na držák článků 18650

Úprava na 2×18650 využívá dva tištěné díly ze stejné sady souborů: **zarážku držáku článků**
a **širší límec LiDARu**. Kapitola 1 ukazuje, jak ji sestavit, včetně bezpečnostních upozornění pro
nabíjecí články.
