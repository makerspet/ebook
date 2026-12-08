# Dodatek D. Wydrukuj części robota w 3D

Plastikowe części robota są open source. Jeśli masz drukarkę 3D, możesz je wydrukować zamiast
kupować. Elektronika, silniki, śruby i drobne elementy nadal pochodzą z zestawu albo z twoich
własnych źródeł.

## Pobierz pliki

Pobierz pliki z sekcji „Download Files for 3D Printing” instrukcji montażu na stronie
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Na tej stronie
zawsze są najnowsze wersje:

- **Pliki 3MF** podstawy, pierścieni LiDAR-u, dystansów LiDAR-u, dystansów płytki, rolki
  podporowej, uchwytów rolki i ogranicznika koszyka na ogniwa 2S
- **Pliki 3MF** kół
- **Pliki 3MF** obejm silników
- Pełny model **Autodesk Fusion 360** (`.f3d`), jeśli chcesz zmodyfikować projekt

Podstawa pasuje do modułu deweloperskiego Maker's Pet ESP32-E.

## Filament

Drukuj części z **PETG**. PLA też się nada, ale mięknie w znacznie niższej temperaturze: robot
z PLA zostawiony na słońcu albo w nagrzanym samochodzie może się odkształcić lub stopić.

## Ustawienia slicera

W slicerze ustaw **Seam Position** (pozycja szwu) na **Random** dla **rolki podporowej** i **kół**.
Przy wyrównanym szwie rolka rytmicznie stuka podczas toczenia, a koła sprawiają, że robot lekko się
kołysze.

## Części, których nie drukujesz

Z listy zawartości zestawu w rozdziale 1 nie drukuje się:

- płytki sterującej BDC-30P i 30-pinowego modułu deweloperskiego Maker's Pet ESP32-E
- LiDAR-u LDROBOT LD14P i jego kabla przejściowego
- dwóch silników N20 z przekładnią i enkoderami oraz dwóch kabli silników
- dwóch opon i metalowej osi rolki
- koszyka na 6 baterii AA
- śrub M3: z łbem stożkowym i z łbem półkulistym z gniazdem sześciokątnym

## Opcjonalnie: przeróbka na koszyk z ogniwami 18650

Przeróbka na 2×18650 wykorzystuje dwie drukowane części z tego samego zestawu plików:
**ogranicznik koszyka** i **szerszy pierścień LiDAR-u**. Rozdział 1 pokazuje, jak ją zmontować,
razem z ostrzeżeniami dotyczącymi bezpieczeństwa ogniw akumulatorowych.
