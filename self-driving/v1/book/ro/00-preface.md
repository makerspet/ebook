# Despre această carte

Acest ghid pas cu pas vă duce de la o pungă cu piese la propriul robot cu LiDAR, care vă
cartografiază locuința și merge singur în orice punct pe care faceți clic pe hartă. Îl veți asambla,
vă veți cartografia locuința, îl veți programa și veți lăsa un asistent AI să-l conducă. Cartea
urmează cursul meu video Maker's Pet, adaugă corecturile și sfaturile adunate de la cei care au
construit robotul după înregistrarea videoclipurilor și pune totul într-un singur loc, pe care îl
puteți citi la bancul de lucru.


## Ce veți construi

Robotul are un diametru de aproximativ 120 mm. Un microcontroler ESP32, programat cu Arduino IDE,
comandă două motoreductoare N20 cu encodere și citește un senzor de distanță LiDAR rotativ. Prin
WiFi, ESP32-ul comunică cu ROS 2, Robot Operating System (sistemul de operare pentru roboți), care
rulează pe PC-ul dumneavoastră. ROS 2 face munca grea: construiește hărțile, determină unde se află
robotul și planifică un traseu care ocolește obstacolele.

Odată construit, robotul poate:

- **Să vă cartografieze locuința complet singur**, folosind SLAM și explorarea frontierelor
- **Să meargă singur** în orice loc ales pe hartă, ocolind obstacolele de pe traseu
- **Să fie condus manual** de la tastatura PC-ului
- **Să afișeze citirile LiDAR-ului** în timp real pe ecran
- **Să ruleze într-o simulare 3D**, cartografiind o lume virtuală și navigând prin ea
- **Să fie reprogramat** în Python sau C++ pentru a-i schimba comportamentul sau a-i prelucra datele de la senzori

![Robotul terminat navighează singur, alături de harta pe care o construiește în timp real.](frames/finished_robot_navigating_on_its_own.jpg)

## De ce aveți nevoie

- **Piesele robotului.** Kitul de asamblare Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) conține tot ce trebuie, inclusiv placa de comandă BDC-30P, un modul de dezvoltare
  Maker's Pet ESP32-E și un LiDAR LDROBOT LD14P. Dacă aveți o imprimantă 3D, puteți imprima singuri
  piesele din plastic; fișierele de imprimare sunt enumerate în anexa D.
- **Șase baterii alcaline AA.**
- **Un PC** cu Windows 10/11 sau Ubuntu 22.04. PC-ul rulează „creierul” robotului, așa că un PC mai
  rapid înseamnă o cartografiere și o navigare mai fluide.
- **O rețea WiFi de 2.4 GHz** la care se pot conecta atât robotul, cât și PC-ul. ESP32-ul nu poate
  folosi banda de 5 GHz.
- **Un cablu USB de date** pentru ESP32. Unele cabluri transmit doar alimentarea și nu vor funcționa.
- **O șurubelniță mică și un clește de dezizolat.**

Nu este necesară nicio experiență în robotică.

**Hardware-ul este opțional.** Puteți învăța și fără un robot fizic. Capitolul 6 rulează un robot
simulat într-o lume 3D pe PC-ul dumneavoastră, unde îl conduceți, cartografiați o cameră și îl
trimiteți spre obiective. Programele din capitolul 7 rulează și pe robotul simulat. Aveți nevoie
doar de PC.

**Cât durează.** Dacă ați mai construit un kit asemănător, socotiți cam o oră pentru fiecare etapă:
instalarea software-ului, asamblarea și punerea în funcțiune. Pentru o primă construcție, rezervați
o zi.

## Cum este organizată cartea

| Capitol | Ce faceți | Videoclip |
|---|---|---|
| 1. Asamblați robotul | Montați piesele mecanice și electrice | 5 min |
| 2. Instalați software-ul pe un PC cu Windows | Instalați Arduino IDE, firmware-ul, WSL2, Docker și un server X | 7 min |
| 3. Încărcați firmware-ul și puneți robotul în funcțiune | Programați ESP32-ul, conectați-l la WiFi și testați motoarele și LiDAR-ul | 9 min |
| 4. Cartografiați-vă locuința conducând robotul | Conduceți robotul de la tastatură pentru a crea prima hartă | 6 min |
| 5. Lăsați robotul să exploreze și să se deplaseze singur | Explorare autonomă și navigare spre obiective | 6 min |
| 6. Exersați în simulare | Aceeași cartografiere și navigare într-un simulator 3D, fără hardware | 10 min |
| 7. Programați-vă robotul | Două programe Python („întoarce-te spre cel mai apropiat obiect”, „urmează-mă”), apoi lăsați un asistent AI să conducă | |
| 8. Folosiți un PC cu Ubuntu | Capitolele 2 și 3, în varianta Linux | 13 min |
| Anexa A | Rularea Ubuntu într-o mașină virtuală pe Windows | 6 min |
| Anexa B | Depanare și întrebări frecvente | |
| Anexa C | Referință rapidă: comenzi, codurile LED-ului și linkuri | |
| Anexa D | Imprimarea 3D a pieselor din plastic ale robotului | |

<div class="keep" markdown="1">
Alegeți-vă traseul:

- **PC cu Windows:** capitolele 1 → 2 → 3 → 4 → 5.
- **PC cu Ubuntu:** capitolele 1 → 8 → 4 → 5.
- **Încă nu aveți robot?** Instalați software-ul pe PC (capitolul 2 sau 8, sărind părțile despre
  Arduino), apoi treceți direct la capitolele 6 și 7.
</div>

Fiecare capitol începe cu un link către videoclipul său. Ilustrațiile sunt cadre din acel
videoclip, așa că, dacă un pas nu e clar dintr-o imagine, puteți urmări porțiunea respectivă din
videoclip.

<div class="page-break"></div>

## Convenții

Comenzile pe care le tastați arată așa:

```
docker container stop makerspet
```

Comenzile care încep cu `docker` se rulează într-o fereastră Windows PowerShell (sau într-un
terminal Ubuntu); cele care încep cu `ros2` se rulează în shell-ul Linux al software-ului
robotului, pe care capitolul 3 vă arată cum să-l deschideți.

!!! update "De la înregistrarea videoclipului"
    Casetele ca aceasta marchează corecturile și completările făcute după publicarea
    videoclipurilor. Acolo unde cartea și un videoclip nu se potrivesc, urmați cartea.

!!! tip
    Sfaturile ușurează un pas sau vă feresc de o greșeală frecventă.

!!! warning
    Avertismentele vă protejează robotul, bateriile sau PC-ul. Vă rog să nu le săriți.

## Versiunile software

Această ediție a fost scrisă pentru firmware-ul Kaia.ai 0.8.0 (ROS 2 Iron), pachetul de plăci ESP32
pentru Arduino 2.0.17 și imaginea Docker `kaiaai/kaiaai:iron`. Este disponibilă și o imagine ROS 2
Jazzy, `kaiaai/kaiaai:jazzy`; vezi capitolul 8.

<div class="page-break"></div>

## Open source și unde găsiți ajutor

Totul în acest proiect este open source. Software-ul robotului are licența Apache 2.0, așa că
sunteți liberi să-i faceți fork și să-l modificați; vă rog doar să păstrați o mențiune a sursei.

Dacă v-ați blocat, consultați mai întâi anexa B. Dacă problema nu este acoperită acolo, întrebați pe
forumul de suport
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) sau pe
[serverul Discord Maker's Pet](https://discord.gg/3y2JKz5T25). Notele de asamblare actualizate se
găsesc întotdeauna la
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Spor la construit!
