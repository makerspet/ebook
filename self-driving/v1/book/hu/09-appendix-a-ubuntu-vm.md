# A függelék. Futtasd az Ubuntut virtuális gépen Windows alatt

Videó (angolul): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Csak akkor használd, ha a WSL2 nem telepíthető"
    Ezt a megoldást nem ajánlom: tapasztalatom szerint virtuális gépen a ROS2 akadozik. Ha teheted,
    használd a WSL2-t.

Itt létrehozol egy virtuális gépet (VM) a személyes használatra ingyenes VMware Workstation
Playerrel, és telepíted rá az Ubuntu 22.04-et. Utána a 8. fejezettel folytatod, és minden parancsot
a virtuális gépen futtatsz. Az Arduino IDE-t meghagyhatod Windowson (2. fejezet), nem kell a
virtuális gépre telepítened.

Körülbelül 50 GB szabad lemezterületre van szükséged, és annyi RAM-ra, hogy legalább 4 GB-ot adhass
a virtuális gépnek; 16 GB RAM a PC-ben kényelmes.

## A VMware Workstation Player telepítése

1. Töltsd le a VMware Workstation windowsos telepítőjét. Ma már ingyenes személyes, oktatási és
   kereskedelmi célra is, licenckulcs nélkül. A videó a VMware Player 17.6.3-as verzióját használja.

    !!! tip "Honnan töltsd le"
        Nekem jó tapasztalatom van a TechSpot oldalával (keress rá: „VMware Workstation
        TechSpot”). Közvetlenül a Broadcomtól is letöltheted, de ahhoz Broadcom-fiók kell, és
        tapasztalatom szerint macerás.

2. Futtasd a telepítőt, fogadd el a licencszerződést, és kattints a **Next** gombra.
3. A **Custom Setup** oldalon hagyd meg az alapértelmezett mappát
   (`C:\Program Files (x86)\VMware\VMware Player\`) és az **Add VMware Workstation console tools
   into system PATH** jelölőnégyzetet. Kattints a **Next** gombra.

    ![A Custom Setup oldal.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. A **User Experience Settings** oldalon válaszd ki a frissítési és a Customer Experience
   beállításokat, majd kattints a **Next** gombra.

5. Hagyd meg a parancsikonokat, kattints a **Next**, majd az **Install** gombra.

## Az Ubuntu 22.04 letöltése

1. Amíg a VMware települ, keress rá az „Ubuntu 22.04 download” kifejezésre, hogy eljuss a
   `releases.ubuntu.com/jammy/` oldalra (a felvétel idején ez a 22.04.5 LTS volt).
2. A **Desktop image** alatt kattints a **64-bit PC (AMD64) desktop image** linkre. Az `.iso` több
   gigabájtos.

![Töltsd le a 64 bites asztali image-et.](yt:q9uG86FcqVA@0:59)

!!! tip
    A 22.04-et töltsd le, ne a legújabb kiadást. A robot ROS2-szoftvere a 22.04-hez van beállítva.

## A virtuális gép létrehozása

1. Indítsd el a VMware Workstation Playert, és kattints a **Create a New Virtual Machine** gombra.

2. Válaszd az **Installer disc image file (iso)** lehetőséget, kattints a **Browse...** gombra, és
   válaszd ki az Ubuntu `.iso` fájlját. A VMware felismeri az „Ubuntu 64-bit 22.04.5” rendszert, és
   az Easy Install módot fogja használni. Kattints a **Next** gombra.

    ![Válaszd ki a letöltött Ubuntu-image-et.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Add meg a teljes nevedet, az Ubuntu-felhasználóneved és a jelszavadat. Kattints a **Next**
   gombra.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Nevezd el a virtuális gépet, például `Ubuntu 22.04`, és a **Location** mezőben adj meg egy
   OneDrive-on kívüli helyet, például `C:\Users\<you>\VM\Ubuntu 22.04`. Kattints a **Next** gombra.

    ![Nevezd el a virtuális gépet, és tárold a OneDrive-on kívül.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "A virtuális gép fájljai ne a OneDrive-on legyenek"
        Az alapértelmezett hely a `...\OneDrive\Documents\Virtual Machines\`. A OneDrive
        folyamatosan mentené a hatalmas, állandóan változó VM-fájlokat, és ez lelassítaná a PC-det
        és a hálózatodat.

5. A **Specify Disk Capacity** oldalon a **Maximum disk size** értékét a javasolt 20 GB helyett
   `50` GB-ra állítom, és a **Store virtual disk as a single file** lehetőséget választom. A fájl
   szükség szerint nő. Kattints a **Next** gombra.

    ![50 GB-os lemez, egyetlen fájlban.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. A **Ready to Create Virtual Machine** oldalon kattints a **Customize Hardware...** gombra.
7. Állítsd be a **Memory** és a **Processors** értékét. Az én PC-mben 16 GB RAM és 8 mag van, ezért
   8 GB-ot (8192 MB) és 4 magot adok a virtuális gépnek. Legalább 4 GB-ot adj neki. Kattints a
   **Close** gombra.

    ![8 GB memória és 4 processzormag.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Hagyd bejelölve a **Power on this virtual machine after creation** négyzetet, és kattints a
   **Finish** gombra.

    ![Összegzés: 50 GB-os lemez, 8192 MB memória, 4 processzormag.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Az Ubuntu telepítése a virtuális gépre

A virtuális gép az Ubuntu telepítőjével indul.

1. Válaszd ki a billentyűzetkiosztást, és kattints a **Continue** gombra.
2. Kövesd a telepítő utasításait. Az alapértelmezések megfelelnek; a lemez, amelyet a telepítő
   töröl, a virtuális gép virtuális lemeze, nem a windowsos meghajtód.
3. Amikor megjelenik az **Installation Complete** üzenet, kattints a **Restart Now** gombra, majd
   jelentkezz be.

!!! warning
    Ha az Ubuntu felajánlja a frissítést 24.04-re, utasítsd el. A könyvben szereplő robotszoftverhez
    22.04 kell.

## A felesleges hardver eltávolítása és a hálózat beállítása

1. Állítsd le a virtuális gépet: rendszermenü (jobbra fent) > **Power Off / Log Out** > **Power
   Off...**.
2. Ha a VMware egy **Removable Devices** tippet mutat, kattints az **OK** gombra. Minden USB-eszköz
   vagy a Windowshoz, vagy a virtuális géphez csatlakozik, a kettőhöz egyszerre nem.

3. A VMware Workstation Playerben kattints jobb gombbal az `Ubuntu 22.04` virtuális gépre, és
   válaszd a **Settings...** parancsot.

    ![Nyisd meg a virtuális gép beállításait.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Jelöld ki és távolítsd el (**Remove**) az Easy Install maradványait: mindkét **CD/DVD (SATA)**
   meghajtót (az Ubuntu `.iso` és az `autoinst.iso`) és a **Floppy** meghajtót (`autoinst.flp`).

    ![Távolítsd el a CD/DVD-meghajtókat és a floppyt.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Hogy a virtuális gép elérhető legyen a helyi hálózatodról, jelöld ki a **Network Adapter**
   elemet, és a **Network connection** beállítást állítsd **NAT**-ról **Bridged: Connected directly
   to the physical network** értékre. A **Replicate physical network connection state** maradjon
   bejelölve.

    ![Állítsd a hálózati kapcsolatot Bridged módra.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Miért bridged?"
        NAT módban a virtuális gép a PC-d IP-címe mögé rejtőzik. Bridged módban saját címet kap a
        hálózatodon, mint egy különálló számítógép.

6. Kattints a **Configure Adapters** gombra, és csak azt a fizikai adaptert jelöld be, amelyet
   használsz. Az én PC-m WiFi-n van, ezért csak a **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**
   marad bejelölve. Nálad más nevek lesznek. Kattints az **OK** gombra.

    ![Hidalás csak a WiFi-adapterre.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Kattints az **OK** gombra, és indítsd el a virtuális gépet.

## A robotszoftver telepítése és az USB-eszközök csatlakoztatása

Folytasd a 8. fejezettel: telepítsd az Arduinót, a Dockert és a ROS2-t, és minden parancsot a
virtuális gépen futtass.

Amikor csatlakoztatsz egy USB-eszközt, például a robot ESP32-paneljét, a VMware megkérdezi, hogy a
Windowshoz (a gazdagéphez) vagy a virtuális géphez kapcsolja-e.

![Az ESP32 CP2102 USB–UART-hídjának csatlakoztatása a gazdagéphez vagy a virtuális géphez.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host**, ha az Arduino IDE Windowson fut.
- **Connect to a virtual machine** (`Ubuntu 22.04`), ha az Arduino IDE a virtuális gépen fut.

Ne jelöld be a **Remember my choice and do not ask again** négyzetet, amíg nem vagy biztos a
dolgodban.
