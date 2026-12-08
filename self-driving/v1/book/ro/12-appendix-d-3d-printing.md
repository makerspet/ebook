# Anexa D. Imprimați 3D piesele robotului

Piesele din plastic ale robotului sunt open source. Dacă aveți o imprimantă 3D, le puteți imprima
în loc să le cumpărați. Electronica, motoarele și elementele de asamblare provin în continuare din
kitul de asamblare sau din propriile surse.

## Descărcați fișierele

Descărcați fișierele din secțiunea „Download Files for 3D Printing” a ghidului de asamblare de la
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Pagina are
întotdeauna cele mai recente versiuni:

- **Fișiere 3MF** pentru bază, inelele LiDAR-ului, distanțierele LiDAR-ului, distanțierele plăcii,
  rola, suporturile rolei și opritorul suportului de acumulatori 2S
- **Fișiere 3MF** pentru roți
- **Fișiere 3MF** pentru bridele motoarelor
- Modelul complet **Autodesk Fusion 360** (`.f3d`), dacă vreți să modificați designul

Baza este făcută pentru modulul de dezvoltare Maker's Pet ESP32-E.

## Filament

Imprimați piesele din **PETG**. Merge și PLA, dar se înmoaie la o temperatură mult mai mică: un
robot din PLA lăsat la soare sau într-o mașină încinsă se poate deforma sau topi.

## Setările slicer-ului

În slicer, setați **Seam Position** (poziția cusăturii) la **Random** pentru **rolă** și pentru
**roți**. Cu o cusătură aliniată, rola bate ritmic când se rostogolește, iar roțile fac robotul să
se clatine ușor.

## Piese care nu se imprimă

Din lista kitului de asamblare din capitolul 1, următoarele nu se imprimă:

- Placa de comandă BDC-30P și modulul de dezvoltare Maker's Pet ESP32-E cu 30 de pini
- LiDAR-ul LDROBOT LD14P și cablul său adaptor
- Două motoreductoare N20 cu encodere și două cabluri de motor
- Două anvelope și axul metalic al rolei
- Suportul pentru 6 baterii AA
- Șuruburi M3: cu cap înecat și cu cap semirotund și locaș hexagonal

## Opțional: modificarea cu suport de acumulatori 18650

Modificarea cu 2×18650 folosește două piese imprimate din același set de fișiere: **opritorul
suportului de acumulatori** și **inelul mai lat al LiDAR-ului**. Capitolul 1 arată cum se
asamblează, împreună cu avertismentele de siguranță pentru acumulatori.
