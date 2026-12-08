# D függelék. Nyomtasd ki a robot alkatrészeit 3D-nyomtatóval

A robot műanyag alkatrészei nyílt forráskódúak. Ha van 3D-nyomtatód, megvásárlás helyett
kinyomtathatod őket. Az elektronika, a motorok és a csavarok ettől még az építőkészletből vagy
saját beszerzésből származnak.

## A fájlok letöltése

A fájlokat az összeszerelési útmutató „Download Files for 3D Printing” szakaszából töltheted le:
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Ezen az oldalon
mindig a legfrissebb verziók vannak:

- **3MF-fájlok** az alaphoz, a LiDAR-gyűrűkhöz, a LiDAR távtartóihoz, a panel távtartóihoz, a
  támasztógörgőhöz, a görgőtartókhoz és a 2S akkutartó ütközőjéhez
- **3MF-fájlok** a kerekekhez
- **3MF-fájlok** a motorbilincsekhez
- A teljes **Autodesk Fusion 360**-modell (`.f3d`), ha módosítani szeretnéd a tervet

Az alap a Maker's Pet ESP32-E fejlesztőmodulhoz készült.

## Filament

Az alkatrészeket **PETG**-ből nyomtasd. A PLA is megfelel, de sokkal alacsonyabb hőmérsékleten
lágyul meg: a napon vagy forró autóban hagyott PLA robot elvetemedhet vagy megolvadhat.

## A szeletelő beállításai

A szeletelőprogramban (slicer) a **támasztógörgőnél** és a **kerekeknél** állítsd a **Seam
Position** (varrat helyzete) beállítást **Random** értékre. Egy vonalba rendezett varrat esetén a
görgő gurulás közben ütemesen kopog, a kerekek miatt pedig a robot enyhén imbolyog.

## Amit nem kell nyomtatni

Az 1. fejezet építőkészlet-listájából ezeket nem nyomtatod:

- BDC-30P meghajtópanel és Maker's Pet ESP32-E 30 tűs fejlesztőmodul
- LDROBOT LD14P LiDAR és az adapterkábele
- Két enkóderes N20-as hajtóműves motor és két motorkábel
- Két gumiabroncs és a görgő fémtengelye
- Elemtartó 6 db AA elemhez
- M3-as csavarok: süllyesztett fejű és lencsefejű imbuszcsavarok

## Opcionális: 18650-es akkutartós átalakítás

A 2×18650-es átalakítás ugyanabból a fájlcsomagból két nyomtatott alkatrészt használ: az
**akkutartó-ütközőt** és a **szélesebb LiDAR-gyűrűt**. Az összeszerelését az 1. fejezet mutatja
be, az akkumulátorcellákra vonatkozó biztonsági figyelmeztetésekkel együtt.
