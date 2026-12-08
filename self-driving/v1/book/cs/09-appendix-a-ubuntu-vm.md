# Příloha A. Spusťte Ubuntu ve virtuálním počítači ve Windows

Video (v angličtině): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Použijte jen tehdy, když nejde nainstalovat WSL2"
    Tento postup nedoporučuji: podle mých zkušeností virtuální počítač ROS2 zpomaluje. Pokud můžete,
    použijte WSL2.

Zde vytvoříte virtuální počítač (VM) ve VMware Workstation Player, který je pro osobní použití
zdarma, a nainstalujete do něj Ubuntu 22.04. Pak pokračujte kapitolou 8 a všechny příkazy spouštějte
ve virtuálním počítači. Arduino IDE můžete místo instalace do VM ponechat ve Windows (kapitola 2).

Potřebujete asi 50 GB volného místa na disku a dost paměti RAM, abyste virtuálnímu počítači mohli
dát aspoň 4 GB; s 16 GB v PC je to pohodlné.

## Nainstalujte VMware Workstation Player

1. Stáhněte instalátor VMware Workstation pro Windows. Nyní je zdarma pro osobní, vzdělávací
   i komerční použití, bez licenčního klíče. Video používá VMware Player 17.6.3.

    !!! tip "Kde stáhnout"
        Mám dobrou zkušenost se stažením z TechSpot (hledejte „VMware Workstation TechSpot“).
        Stáhnout ho můžete i přímo od Broadcomu, k tomu ale potřebujete účet Broadcom a podle mých
        zkušeností je to otrava.

2. Spusťte instalátor, přijměte licenční smlouvu a klikněte na **Next**.
3. Na stránce **Custom Setup** ponechte výchozí složku
   (`C:\Program Files (x86)\VMware\VMware Player\`) a zaškrtnuté políčko **Add VMware Workstation
   console tools into system PATH**. Klikněte na **Next**.

    ![Stránka Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Na stránce **User Experience Settings** zvolte možnosti aktualizací a programu Customer
   Experience a klikněte na **Next**.

5. Ponechte zástupce, klikněte na **Next** a pak na **Install**.

## Stáhněte Ubuntu 22.04

1. Zatímco se VMware instaluje, vyhledejte „Ubuntu 22.04 download“ a dostanete se na
   `releases.ubuntu.com/jammy/` (v době natáčení 22.04.5 LTS).
2. V části **Desktop image** klikněte na **64-bit PC (AMD64) desktop image**. Soubor `.iso` má
   několik gigabajtů.

![Stáhněte 64bitový obraz pro desktop.](yt:q9uG86FcqVA@0:59)

!!! tip
    Stáhněte verzi 22.04, ne nejnovější vydání. Software ROS2 pro robota je připravený pro 22.04.

## Vytvořte virtuální počítač

1. Spusťte VMware Workstation Player a klikněte na **Create a New Virtual Machine**.

2. Vyberte **Installer disc image file (iso)**, klikněte na **Browse...** a zvolte soubor `.iso`
   s Ubuntu. VMware rozpozná „Ubuntu 64-bit 22.04.5“ a použije Easy Install. Klikněte na **Next**.

    ![Vyberte stažený obraz Ubuntu.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Zadejte své celé jméno, uživatelské jméno pro Ubuntu a heslo. Klikněte na **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Pojmenujte VM, například `Ubuntu 22.04`, a nastavte **Location** mimo OneDrive, například
   `C:\Users\<you>\VM\Ubuntu 22.04`. Klikněte na **Next**.

    ![Pojmenujte VM a uložte ho mimo OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Soubory VM nedávejte na OneDrive"
        Výchozí umístění je `...\OneDrive\Documents\Virtual Machines\`. OneDrive by neustále
        zálohoval obrovské, stále se měnící soubory VM a zpomaloval by vaše PC i síť.

5. Na stránce **Specify Disk Capacity** nastavuji **Maximum disk size** na `50` GB místo doporučených
   20 GB a volím **Store virtual disk as a single file**. Soubor roste podle potřeby. Klikněte na
   **Next**.

    ![Disk 50 GB, jeden soubor.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Na stránce **Ready to Create Virtual Machine** klikněte na **Customize Hardware...**.
7. Nastavte **Memory** a **Processors**. Moje PC má 16 GB a 8 jader, takže virtuálnímu počítači
   dávám 8 GB (8192 MB) a 4 jádra. Použijte aspoň 4 GB. Klikněte na **Close**.

    ![Paměť 8 GB a 4 jádra procesoru.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Ponechte zaškrtnuté **Power on this virtual machine after creation** a klikněte na **Finish**.

    ![Souhrn: disk 50 GB, paměť 8192 MB, 4 jádra CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Nainstalujte Ubuntu do VM

Virtuální počítač nastartuje do instalátoru Ubuntu.

1. Zvolte rozložení klávesnice a klikněte na **Continue**.
2. Postupujte podle pokynů instalátoru. Výchozí volby fungují; disk, který instalátor smaže, je
   virtuální disk VM, ne váš disk s Windows.
3. Když se objeví **Installation Complete**, klikněte na **Restart Now** a pak se přihlaste.

!!! warning
    Pokud vám Ubuntu nabídne upgrade na 24.04, odmítněte ho. Software robota v této knize potřebuje
    22.04.

## Odeberte nepotřebný hardware a nastavte síť

1. Vypněte VM: systémová nabídka (vpravo nahoře) > **Power Off / Log Out** > **Power Off...**.
2. Pokud VMware zobrazí nápovědu **Removable Devices**, klikněte na **OK**. Každé zařízení USB se
   připojí buď k Windows, nebo k VM, ne k oběma.

3. Ve VMware Workstation Player klikněte pravým tlačítkem na svůj VM `Ubuntu 22.04` a zvolte
   **Settings...**.

    ![Otevřete nastavení VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Vyberte a odeberte (**Remove**) pozůstatky z Easy Install: obě jednotky **CD/DVD (SATA)** (soubor
   `.iso` s Ubuntu a `autoinst.iso`) a disketovou jednotku **Floppy** (`autoinst.flp`).

    ![Odeberte jednotky CD/DVD a disketu.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Aby byl VM dostupný z vaší místní sítě, vyberte **Network Adapter** a změňte **Network
   connection** z **NAT** na **Bridged: Connected directly to the physical network**. Ponechte
   zaškrtnuté **Replicate physical network connection state**.

    ![Nastavte síťové připojení na Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Proč Bridged?"
        S NAT se VM skrývá za IP adresou vašeho PC. Bridged mu dá vlastní adresu ve vaší síti,
        jako by šlo o samostatný počítač.

6. Klikněte na **Configure Adapters** a zaškrtněte jen fyzický adaptér, který používáte. Moje PC je
   na Wi-Fi, takže ponechávám jen **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. Vaše názvy
   budou jiné. Klikněte na **OK**.

    ![Přemostění jen na adaptér Wi-Fi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Klikněte na **OK** a spusťte VM.

## Nainstalujte software robota a připojte zařízení USB

Pokračujte kapitolou 8: nainstalujte Arduino, Docker a ROS2 a všechny příkazy spouštějte ve
virtuálním počítači.

Když připojíte zařízení USB, například desku ESP32 robota, VMware se zeptá, zda ho připojit
k Windows (hostiteli), nebo k VM.

![Připojte převodník USB-UART CP2102 na ESP32 k hostiteli, nebo k VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host**, pokud Arduino IDE běží ve Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`), pokud Arduino IDE běží ve VM.

Políčko **Remember my choice and do not ask again** nezaškrtávejte, dokud si nejste jistí.
