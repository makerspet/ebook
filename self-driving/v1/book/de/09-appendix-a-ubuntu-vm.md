# Anhang A. Ubuntu in einer virtuellen Maschine unter Windows ausführen

Video (auf Englisch): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Nur verwenden, wenn sich WSL2 nicht installieren lässt"
    Ich empfehle diesen Weg nicht: Nach meiner Erfahrung macht eine virtuelle Maschine ROS2 träge.
    Nimm WSL2, wenn es irgendwie geht.

Hier erstellst du eine virtuelle Maschine (VM) mit VMware Workstation Player, das für den privaten
Gebrauch kostenlos ist, und installierst darin Ubuntu 22.04. Danach machst du mit Kapitel 8 weiter
und führst jeden Befehl in der VM aus. Die Arduino IDE kannst du unter Windows behalten (Kapitel 2),
statt sie in der VM zu installieren.

Du brauchst etwa 50 GB freien Speicherplatz und genug RAM, um der VM mindestens 4 GB zu geben; mit
16 GB im PC arbeitet es sich bequem.

## VMware Workstation Player installieren

1. Lade das Installationsprogramm von VMware Workstation für Windows herunter. Es ist inzwischen für
   private, schulische und kommerzielle Nutzung kostenlos, ohne Lizenzschlüssel. Das Video verwendet
   VMware Player 17.6.3.

    !!! tip "Wo du es herunterlädst"
        Mit dem Download von TechSpot habe ich gute Erfahrungen gemacht (suche nach "VMware
        Workstation TechSpot"). Du kannst es auch direkt bei Broadcom herunterladen, dafür brauchst
        du aber ein Broadcom-Konto, und nach meiner Erfahrung ist das mühsam.

2. Starte das Installationsprogramm, akzeptiere die Lizenzvereinbarung und klicke auf **Next**.
3. Behalte auf der Seite **Custom Setup** den Standardordner
   (`C:\Program Files (x86)\VMware\VMware Player\`) und das Häkchen bei **Add VMware Workstation
   console tools into system PATH**. Klicke auf **Next**.

    ![Die Seite Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Wähle auf **User Experience Settings** deine Optionen für Updates und das Customer Experience
   Program und klicke auf **Next**.

5. Behalte die Verknüpfungen, klicke auf **Next** und dann auf **Install**.

## Ubuntu 22.04 herunterladen

1. Während VMware installiert wird, suche nach "Ubuntu 22.04 download", um zu
   `releases.ubuntu.com/jammy/` zu gelangen (zur Zeit der Aufnahme 22.04.5 LTS).
2. Klicke unter **Desktop image** auf **64-bit PC (AMD64) desktop image**. Die `.iso`-Datei ist
   mehrere Gigabyte groß.

![Das 64-Bit-Desktop-Image herunterladen.](yt:q9uG86FcqVA@0:59)

!!! tip
    Lade 22.04 herunter, nicht die neueste Version. Die ROS2-Software des Roboters ist auf 22.04
    ausgelegt.

## Die virtuelle Maschine erstellen

1. Starte VMware Workstation Player und klicke auf **Create a New Virtual Machine**.

2. Wähle **Installer disc image file (iso)**, klicke auf **Browse...** und wähle die Ubuntu-`.iso`.
   VMware erkennt "Ubuntu 64-bit 22.04.5" und verwendet Easy Install. Klicke auf **Next**.

    ![Das heruntergeladene Ubuntu-Image auswählen.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Gib deinen vollständigen Namen, deinen Ubuntu-Benutzernamen und ein Passwort ein. Klicke auf
   **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Gib der VM einen Namen, zum Beispiel `Ubuntu 22.04`, und lege **Location** außerhalb von OneDrive
   fest, zum Beispiel `C:\Users\<you>\VM\Ubuntu 22.04`. Klicke auf **Next**.

    ![Die VM benennen und außerhalb von OneDrive speichern.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "VM-Dateien nicht in OneDrive ablegen"
        Der Standardort ist `...\OneDrive\Documents\Virtual Machines\`. OneDrive würde die riesigen,
        ständig veränderten VM-Dateien immer wieder sichern und damit deinen PC und dein Netzwerk
        ausbremsen.

5. Auf **Specify Disk Capacity** stelle ich **Maximum disk size** auf `50` GB statt der empfohlenen
   20 GB und wähle **Store virtual disk as a single file**. Die Datei wächst bei Bedarf. Klicke auf
   **Next**.

    ![50-GB-Festplatte, eine einzelne Datei.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Klicke auf **Ready to Create Virtual Machine** auf **Customize Hardware...**.
7. Stelle **Memory** und **Processors** ein. Mein PC hat 16 GB und 8 Kerne, also gebe ich der VM
   8 GB (8192 MB) und 4 Kerne. Nimm mindestens 4 GB. Klicke auf **Close**.

    ![8 GB Arbeitsspeicher und 4 Prozessorkerne.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Lass **Power on this virtual machine after creation** angehakt und klicke auf **Finish**.

    ![Zusammenfassung: 50-GB-Festplatte, 8192 MB Arbeitsspeicher, 4 CPU-Kerne.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Ubuntu in der VM installieren

Die VM startet in das Ubuntu-Installationsprogramm.

1. Wähle dein Tastaturlayout und klicke auf **Continue**.
2. Folge den Anweisungen des Installationsprogramms. Die Voreinstellungen passen; die Festplatte,
   die es löscht, ist die virtuelle Festplatte der VM, nicht dein Windows-Laufwerk.
3. Wenn **Installation Complete** erscheint, klicke auf **Restart Now** und melde dich dann an.

!!! warning
    Wenn Ubuntu ein Upgrade auf 24.04 anbietet, lehne ab. Die Robotersoftware in diesem Buch
    braucht 22.04.

## Unnötige Hardware entfernen und das Netzwerk einrichten

1. Fahre die VM herunter: Systemmenü (oben rechts) > **Power Off / Log Out** > **Power Off...**.
2. Wenn VMware einen Hinweis zu **Removable Devices** zeigt, klicke auf **OK**. Jedes USB-Gerät ist
   entweder mit Windows oder mit der VM verbunden, nicht mit beiden.

3. Klicke in VMware Workstation Player mit der rechten Maustaste auf deine VM `Ubuntu 22.04` und
   wähle **Settings...**.

    ![Die Einstellungen der VM öffnen.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Wähle die Überbleibsel von Easy Install aus und entferne sie mit **Remove**: beide Laufwerke
   **CD/DVD (SATA)** (die Ubuntu-`.iso` und `autoinst.iso`) und das **Floppy** (`autoinst.flp`).

    ![Die CD/DVD-Laufwerke und das Diskettenlaufwerk entfernen.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Damit die VM aus deinem lokalen Netzwerk erreichbar ist, wähle **Network Adapter** und ändere
   **Network connection** von **NAT** auf **Bridged: Connected directly to the physical network**.
   Lass **Replicate physical network connection state** angehakt.

    ![Die Netzwerkverbindung auf Bridged stellen.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Warum Bridged?"
        Mit NAT versteckt sich die VM hinter der IP-Adresse deines PCs. Bridged gibt ihr eine eigene
        Adresse in deinem Netzwerk, wie einem separaten Computer.

6. Klicke auf **Configure Adapters** und hake nur den physischen Adapter an, den du verwendest. Mein
   PC hängt am WLAN, also behalte ich nur **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Deine
   Namen werden anders sein. Klicke auf **OK**.

    ![Nur zum WLAN-Adapter bridgen.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Klicke auf **OK** und starte die VM.

## Die Robotersoftware installieren und USB-Geräte verbinden

Mach mit Kapitel 8 weiter, um Arduino, Docker und ROS2 zu installieren, und führe jeden Befehl in
der VM aus.

Wenn du ein USB-Gerät anschließt, etwa die ESP32-Platine des Roboters, fragt VMware, ob es mit
Windows (dem Host) oder mit der VM verbunden werden soll.

![Die USB-zu-UART-Brücke CP2102 des ESP32 mit dem Host oder der VM verbinden.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host**, wenn die Arduino IDE unter Windows läuft.
- **Connect to a virtual machine** (`Ubuntu 22.04`), wenn die Arduino IDE in der VM läuft.

Hake **Remember my choice and do not ask again** erst an, wenn du dir sicher bist.
