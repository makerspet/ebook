# Anexa A. Rulați Ubuntu într-o mașină virtuală pe Windows

Videoclip (în engleză): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Folosiți această variantă doar dacă WSL2 nu se instalează"
    Nu recomand această abordare: din experiența mea, o mașină virtuală face ca ROS2 să meargă
    greoi. Folosiți WSL2 dacă puteți.

Aici veți crea o mașină virtuală (VM) cu VMware Workstation Player, gratuit pentru uz personal, și
veți instala Ubuntu 22.04 în ea. Apoi continuați cu capitolul 8, rulând fiecare comandă în VM.
Puteți păstra Arduino IDE pe Windows (capitolul 2) în loc să-l instalați în VM.

Aveți nevoie de aproximativ 50 GB de spațiu liber pe disc și de suficientă memorie RAM pentru a-i da
VM-ului cel puțin 4 GB; 16 GB în PC sunt confortabili.

## Instalați VMware Workstation Player

1. Descărcați programul de instalare VMware Workstation pentru Windows. Acum este gratuit pentru uz
   personal, educațional și comercial, fără cheie de licență. Videoclipul folosește VMware Player
   17.6.3.

    !!! tip "De unde îl descărcați"
        Am avut o experiență bună descărcându-l de pe TechSpot (căutați „VMware Workstation
        TechSpot”). Îl puteți descărca și direct de la Broadcom, dar aveți nevoie de un cont
        Broadcom și, din experiența mea, e complicat.

2. Rulați programul de instalare, acceptați acordul de licență și faceți clic pe **Next**.
3. În pagina **Custom Setup**, păstrați folderul implicit
   (`C:\Program Files (x86)\VMware\VMware Player\`) și bifa **Add VMware Workstation console tools
   into system PATH**. Faceți clic pe **Next**.

    ![Pagina Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. În pagina **User Experience Settings**, alegeți opțiunile pentru actualizări și Customer
   Experience și faceți clic pe **Next**.

5. Păstrați scurtăturile, faceți clic pe **Next**, apoi pe **Install**.

## Descărcați Ubuntu 22.04

1. Cât timp se instalează VMware, căutați „Ubuntu 22.04 download” pentru a ajunge la
   `releases.ubuntu.com/jammy/` (22.04.5 LTS la momentul înregistrării).
2. La **Desktop image**, faceți clic pe **64-bit PC (AMD64) desktop image**. Fișierul `.iso` are
   câțiva gigaocteți.

![Descărcați imaginea desktop pe 64 de biți.](yt:q9uG86FcqVA@0:59)

!!! tip
    Descărcați 22.04, nu cea mai nouă versiune. Software-ul ROS2 al robotului este configurat pentru
    22.04.

## Creați mașina virtuală

1. Porniți VMware Workstation Player și faceți clic pe **Create a New Virtual Machine**.

2. Selectați **Installer disc image file (iso)**, faceți clic pe **Browse...** și alegeți fișierul
   `.iso` Ubuntu. VMware detectează „Ubuntu 64-bit 22.04.5” și va folosi Easy Install. Faceți clic
   pe **Next**.

    ![Selectați imaginea Ubuntu descărcată.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Introduceți numele complet, numele de utilizator Ubuntu și parola. Faceți clic pe **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Dați un nume VM-ului, de exemplu `Ubuntu 22.04`, și setați **Location** în afara OneDrive, de
   exemplu `C:\Users\<you>\VM\Ubuntu 22.04`. Faceți clic pe **Next**.

    ![Denumiți VM-ul și salvați-l în afara OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Țineți fișierele VM-ului în afara OneDrive"
        Locația implicită este `...\OneDrive\Documents\Virtual Machines\`. OneDrive ar face
        continuu copii de rezervă ale fișierelor VM-ului, uriașe și mereu în schimbare, încetinind
        PC-ul și rețeaua.

5. În pagina **Specify Disk Capacity**, eu setez **Maximum disk size** la `50` GB în loc de cei 20 GB
   recomandați și aleg **Store virtual disk as a single file**. Fișierul crește după nevoie. Faceți
   clic pe **Next**.

    ![Disc de 50 GB, un singur fișier.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. În pagina **Ready to Create Virtual Machine**, faceți clic pe **Customize Hardware...**.
7. Setați **Memory** și **Processors**. PC-ul meu are 16 GB și 8 nuclee, așa că îi dau VM-ului 8 GB
   (8192 MB) și 4 nuclee. Folosiți cel puțin 4 GB. Faceți clic pe **Close**.

    ![8 GB de memorie și 4 nuclee de procesor.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Lăsați bifat **Power on this virtual machine after creation** și faceți clic pe **Finish**.

    ![Rezumat: disc de 50 GB, 8192 MB de memorie, 4 nuclee CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Instalați Ubuntu în VM

VM-ul pornește în programul de instalare Ubuntu.

1. Alegeți aranjamentul tastaturii și faceți clic pe **Continue**.
2. Urmați indicațiile programului de instalare. Valorile implicite funcționează; discul pe care îl
   șterge este discul virtual al VM-ului, nu unitatea Windows.
3. Când apare **Installation Complete**, faceți clic pe **Restart Now**, apoi autentificați-vă.

!!! warning
    Dacă Ubuntu vă propune actualizarea la 24.04, refuzați. Software-ul robotului din această carte
    are nevoie de 22.04.

## Eliminați hardware-ul inutil și configurați rețeaua

1. Opriți VM-ul: meniul de sistem (dreapta sus) > **Power Off / Log Out** > **Power Off...**.
2. Dacă VMware afișează un mesaj **Removable Devices**, faceți clic pe **OK**. Fiecare dispozitiv USB
   se conectează fie la Windows, fie la VM, nu la amândouă.

3. În VMware Workstation Player, faceți clic dreapta pe VM-ul `Ubuntu 22.04` și alegeți
   **Settings...**.

    ![Deschideți setările VM-ului.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Selectați și eliminați (**Remove**) resturile lăsate de Easy Install: ambele unități **CD/DVD
   (SATA)** (fișierul `.iso` Ubuntu și `autoinst.iso`) și **Floppy** (`autoinst.flp`).

    ![Eliminați unitățile CD/DVD și floppy-ul.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Ca VM-ul să fie accesibil din rețeaua locală, selectați **Network Adapter** și schimbați
   **Network connection** din **NAT** în **Bridged: Connected directly to the physical network**.
   Lăsați bifat **Replicate physical network connection state**.

    ![Setați conexiunea de rețea la Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "De ce Bridged?"
        Cu NAT, VM-ul se ascunde în spatele adresei IP a PC-ului. Bridged îi dă propria adresă în
        rețea, ca unui calculator separat.

6. Faceți clic pe **Configure Adapters** și bifați doar adaptorul fizic pe care îl folosiți. PC-ul
   meu este pe Wi-Fi, așa că păstrez doar **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Numele
   de la dumneavoastră vor fi diferite. Faceți clic pe **OK**.

    ![Bridge doar către adaptorul Wi-Fi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Faceți clic pe **OK** și porniți VM-ul.

## Instalați software-ul robotului și conectați dispozitivele USB

Continuați cu capitolul 8 pentru a instala Arduino, Docker și ROS2, rulând fiecare comandă în VM.

Când conectați un dispozitiv USB, cum ar fi placa ESP32 a robotului, VMware vă întreabă dacă să-l
conecteze la Windows (gazda) sau la VM.

![Conectați puntea USB–UART CP2102 a ESP32-ului la gazdă sau la VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host**, dacă Arduino IDE rulează pe Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`), dacă Arduino IDE rulează în VM.

Nu bifați **Remember my choice and do not ask again** până nu sunteți siguri.
