# O této knize

Tento návod vás krok za krokem dovede od sáčku dílů k vlastnímu robotovi s LiDARem, který zmapuje
váš domov a sám dojede na libovolné místo, na které kliknete v mapě. Robota sestavíte, zmapujete
s ním okolí, naprogramujete ho a necháte ho řídit AI asistenta. Kniha vychází z mého videokurzu
Maker's Pet, doplňuje opravy a tipy, které jsem po natočení videí posbíral od lidí, kteří robota
postavili, a shrnuje vše na jedno místo, ze kterého můžete číst přímo u pracovního stolu.


## Co postavíte

Robot má průměr asi 120 mm. Mikrokontrolér ESP32, programovaný v Arduino IDE, pohání dva motory
N20 s převodovkou a enkodéry a čte data z rotačního LiDARu, senzoru vzdálenosti. Přes WiFi
komunikuje ESP32 s ROS 2 (Robot Operating System, operační systém pro roboty), který běží na vašem
PC. ROS 2 odvede tu nejtěžší práci: staví mapy, určuje, kde se robot nachází, a plánuje cestu kolem
překážek.

Hotový robot umí:

- **Zmapovat okolí zcela samostatně** pomocí SLAM a průzkumu hranic (frontier exploration)
- **Sám dojet** na libovolné místo, které vyberete v mapě, a cestou se vyhýbat překážkám
- **Jezdit pod ručním řízením** z klávesnice vašeho PC
- **Zobrazovat data z LiDARu** živě na obrazovce
- **Běžet ve 3D simulaci**, kde mapuje virtuální svět a naviguje v něm
- **Nechat se přeprogramovat** v Pythonu nebo C++, abyste změnili jeho chování nebo zpracovali data z jeho senzorů

![Hotový robot navigující samostatně vedle živé mapy, kterou si staví.](frames/finished_robot_navigating_on_its_own.jpg)

## Co budete potřebovat

- **Díly robota.** Stavebnice Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) obsahuje vše, včetně řídicí desky BDC-30P, vývojového modulu Maker's Pet ESP32-E
  a LiDARu LDROBOT LD14P. Pokud máte 3D tiskárnu, můžete si plastové díly vytisknout sami; soubory
  pro tisk najdete v příloze D.
- **Šest alkalických baterií AA.**
- **PC** s Windows 10/11 nebo Ubuntu 22.04. Na PC běží „mozek“ robota, takže čím rychlejší PC, tím
  plynulejší mapování a navigace.
- **Síť WiFi 2.4 GHz**, ke které se může připojit robot i PC. ESP32 neumí pracovat v pásmu 5 GHz.
- **Datový kabel USB** pro ESP32. Některé kabely vedou jen napájení a fungovat nebudou.
- **Malý šroubovák a odizolovací kleště.**

Žádné zkušenosti s robotikou nepotřebujete.

**Hardware je volitelný.** Učit se můžete i bez fyzického robota. V kapitole 6 poběží na vašem PC
simulovaný robot ve 3D světě: budete ho řídit, zmapujete místnost a budete ho posílat k cílům.
Programy z kapitoly 7 běží i na simulovaném robotovi. Stačí vám jen PC.

**Kolik času to zabere.** Pokud jste už podobnou stavebnici stavěli, počítejte zhruba s hodinou na
instalaci softwaru, hodinou na sestavení a hodinou na oživení. Na první stavbu si vyhraďte celý den.

## Jak je kniha uspořádaná

| Kapitola | Co budete dělat | Video |
|---|---|---|
| 1. Sestavte robota | Sestavíte mechanické a elektrické díly | 5 min |
| 2. Nainstalujte software na PC s Windows | Nainstalujete Arduino IDE, firmware, WSL2, Docker a X server | 7 min |
| 3. Nahrajte firmware a oživte robota | Flashnete ESP32, připojíte ho k WiFi a otestujete motory a LiDAR | 9 min |
| 4. Zmapujte okolí ručním řízením robota | Řízením z klávesnice vytvoříte svou první mapu | 6 min |
| 5. Nechte robota prozkoumávat a jezdit samostatně | Autonomní průzkum a navigace k cílům | 6 min |
| 6. Trénujte v simulaci | Stejné mapování a navigace ve 3D simulátoru, bez hardwaru | 10 min |
| 7. Naprogramujte svého robota | Dva programy v Pythonu („Otoč se k nejbližšímu předmětu“, „Následuj mě“), pak řízení necháte na AI asistentovi | |
| 8. Použijte místo toho PC s Ubuntu | Kapitoly 2 a 3 na Linuxu | 13 min |
| Příloha A | Ubuntu ve virtuálním počítači ve Windows | 6 min |
| Příloha B | Řešení problémů a časté dotazy | |
| Příloha C | Rychlý přehled: příkazy, kódy LED a odkazy | |
| Příloha D | 3D tisk plastových dílů robota | |

<div class="keep" markdown="1">
Zvolte si cestu:

- **PC s Windows:** kapitoly 1 → 2 → 3 → 4 → 5.
- **PC s Ubuntu:** kapitoly 1 → 8 → 4 → 5.
- **Ještě nemáte robota?** Nainstalujte software na PC (kapitola 2 nebo 8, části o Arduinu
  přeskočte) a pak pokračujte rovnou kapitolami 6 a 7.
</div>

Každá kapitola začíná odkazem na své video. Ilustrace jsou snímky z tohoto videa, takže když krok
z obrázku není jasný, můžete si danou část videa pustit.

<div class="page-break"></div>

## Konvence

Příkazy, které zadáváte, vypadají takto:

```
docker container stop makerspet
```

Příkazy začínající `docker` se spouštějí v okně Windows PowerShell (nebo v terminálu Ubuntu);
příkazy začínající `ros2` se spouštějí v linuxovém shellu softwaru robota, který se naučíte otevírat
v kapitole 3.

!!! update "Od natočení videa"
    Takové rámečky označují opravy a doplňky, které vznikly po zveřejnění videí.
    Pokud se kniha a video rozcházejí, řiďte se knihou.

!!! tip
    Tipy usnadňují krok nebo vás chrání před častou chybou.

!!! warning
    Upozornění chrání vašeho robota, baterie nebo PC. Prosím, nepřeskakujte je.

## Verze softwaru

Toto vydání bylo napsáno pro firmware Kaia.ai 0.8.0 (ROS 2 Iron), balíček desek ESP32 pro Arduino
2.0.17 a obraz Dockeru `kaiaai/kaiaai:iron`. K dispozici je také obraz s ROS 2 Jazzy,
`kaiaai/kaiaai:jazzy`; viz kapitolu 8.

<div class="page-break"></div>

## Open source a kde hledat pomoc

Vše v tomto projektu je open source. Software robota je pod licencí Apache 2.0, takže ho klidně
forkněte a upravujte; jen prosím zachovejte uvedení původu.

Pokud se zaseknete, nejprve se podívejte do přílohy B. Pokud váš problém neřeší, zeptejte se na fóru
podpory [github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions)
nebo na [serveru Maker's Pet na Discordu](https://discord.gg/3y2JKz5T25). Aktuální poznámky ke stavbě
najdete vždy na [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

Hodně zdaru při stavbě!
