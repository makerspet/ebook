# Dodatek A. Uruchom Ubuntu w maszynie wirtualnej w systemie Windows

Wideo (po angielsku): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "Tylko wtedy, gdy WSL2 nie chce się zainstalować"
    Nie polecam tego sposobu: z mojego doświadczenia maszyna wirtualna sprawia, że ROS 2 działa
    z opóźnieniami. Jeśli możesz, używaj WSL2.

Tutaj utworzysz maszynę wirtualną (VM) w programie VMware Workstation Player, darmowym do użytku
osobistego, i zainstalujesz w niej Ubuntu 22.04. Następnie przejdź do rozdziału 8 i wykonuj każde
polecenie wewnątrz maszyny wirtualnej. Arduino IDE możesz zostawić w Windows (rozdział 2) zamiast
instalować je w maszynie wirtualnej.

Potrzebujesz około 50 GB wolnego miejsca na dysku i tyle pamięci RAM, aby dać maszynie wirtualnej
co najmniej 4 GB; komfortowo jest przy 16 GB w komputerze.

## Zainstaluj VMware Workstation Player

1. Pobierz instalator VMware Workstation dla Windows. Jest teraz darmowy do użytku osobistego,
   edukacyjnego i komercyjnego, bez klucza licencyjnego. W filmie użyto VMware Player 17.6.3.

    !!! tip "Skąd pobrać"
        Dobrze sprawdziło mi się pobieranie z TechSpot (wyszukaj „VMware Workstation
        TechSpot”). Możesz też pobrać go bezpośrednio od Broadcom, ale wymaga to konta Broadcom
        i z mojego doświadczenia jest uciążliwe.

2. Uruchom instalator, zaakceptuj umowę licencyjną i kliknij **Next**.
3. Na stronie **Custom Setup** zostaw domyślny folder
   (`C:\Program Files (x86)\VMware\VMware Player\`) i zaznaczone pole **Add VMware Workstation
   console tools into system PATH**. Kliknij **Next**.

    ![Strona Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. Na stronie **User Experience Settings** wybierz opcje aktualizacji i Customer Experience, po
   czym kliknij **Next**.

5. Zostaw skróty, kliknij **Next**, a potem **Install**.

## Pobierz Ubuntu 22.04

1. Podczas instalacji VMware wyszukaj „Ubuntu 22.04 download”, aby trafić na
   `releases.ubuntu.com/jammy/` (w czasie nagrywania 22.04.5 LTS).
2. W sekcji **Desktop image** kliknij **64-bit PC (AMD64) desktop image**. Plik `.iso` ma kilka
   gigabajtów.

![Pobierz 64-bitowy obraz desktop.](yt:q9uG86FcqVA@0:59)

!!! tip
    Pobierz 22.04, a nie najnowsze wydanie. Oprogramowanie ROS 2 robota jest przygotowane dla 22.04.

## Utwórz maszynę wirtualną

1. Uruchom VMware Workstation Player i kliknij **Create a New Virtual Machine**.

2. Wybierz **Installer disc image file (iso)**, kliknij **Browse...** i wskaż plik `.iso` z Ubuntu.
   VMware wykryje „Ubuntu 64-bit 22.04.5” i użyje Easy Install. Kliknij **Next**.

    ![Wybierz pobrany obraz Ubuntu.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. Wpisz imię i nazwisko, nazwę użytkownika Ubuntu i hasło. Kliknij **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. Nazwij maszynę wirtualną, na przykład `Ubuntu 22.04`, i ustaw **Location** poza OneDrive, na
   przykład `C:\Users\<you>\VM\Ubuntu 22.04`. Kliknij **Next**.

    ![Nazwij maszynę wirtualną i zapisz ją poza OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "Trzymaj pliki maszyny wirtualnej poza OneDrive"
        Domyślna lokalizacja to `...\OneDrive\Documents\Virtual Machines\`. OneDrive bez przerwy
        robiłby kopię zapasową ogromnych, stale zmieniających się plików maszyny wirtualnej,
        spowalniając komputer i sieć.

5. Na stronie **Specify Disk Capacity** ustawiam **Maximum disk size** na `50` GB zamiast
   zalecanych 20 GB i wybieram **Store virtual disk as a single file**. Plik rośnie w miarę
   potrzeb. Kliknij **Next**.

    ![Dysk 50 GB w jednym pliku.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. Na stronie **Ready to Create Virtual Machine** kliknij **Customize Hardware...**.
7. Ustaw **Memory** i **Processors**. Mój komputer ma 16 GB i 8 rdzeni, więc daję maszynie
   wirtualnej 8 GB (8192 MB) i 4 rdzenie. Daj jej co najmniej 4 GB. Kliknij **Close**.

    ![8 GB pamięci i 4 rdzenie procesora.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. Zostaw zaznaczone **Power on this virtual machine after creation** i kliknij **Finish**.

    ![Podsumowanie: dysk 50 GB, 8192 MB pamięci, 4 rdzenie CPU.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## Zainstaluj Ubuntu w maszynie wirtualnej

Maszyna wirtualna uruchamia się w instalatorze Ubuntu.

1. Wybierz układ klawiatury i kliknij **Continue**.
2. Postępuj według poleceń instalatora. Ustawienia domyślne działają; dysk, który instalator
   wymaże, to wirtualny dysk maszyny, a nie dysk z Windows.
3. Gdy pojawi się **Installation Complete**, kliknij **Restart Now**, a potem zaloguj się.

!!! warning
    Jeśli Ubuntu zaproponuje aktualizację do 24.04, odmów. Oprogramowanie robota z tej książki
    wymaga 22.04.

## Usuń zbędny sprzęt i skonfiguruj sieć

1. Wyłącz maszynę wirtualną: menu systemowe (prawy górny róg) > **Power Off / Log Out** >
   **Power Off...**.
2. Jeśli VMware pokaże podpowiedź **Removable Devices**, kliknij **OK**. Każde urządzenie USB
   łączy się albo z Windows, albo z maszyną wirtualną, nie z oboma naraz.

3. W VMware Workstation Player kliknij prawym przyciskiem maszynę `Ubuntu 22.04` i wybierz
   **Settings...**.

    ![Otwórz ustawienia maszyny wirtualnej.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. Zaznacz i usuń (**Remove**) pozostałości po Easy Install: oba napędy **CD/DVD (SATA)** (plik
   `.iso` z Ubuntu i `autoinst.iso`) oraz stację dyskietek **Floppy** (`autoinst.flp`).

    ![Usuń napędy CD/DVD i stację dyskietek.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. Aby maszyna wirtualna była dostępna z sieci lokalnej, wybierz **Network Adapter** i zmień
   **Network connection** z **NAT** na **Bridged: Connected directly to the physical network**.
   Zostaw zaznaczone **Replicate physical network connection state**.

    ![Ustaw połączenie sieciowe na Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "Dlaczego Bridged?"
        Przy NAT maszyna wirtualna chowa się za adresem IP twojego komputera. Bridged daje jej
        własny adres w sieci, jak osobnemu komputerowi.

6. Kliknij **Configure Adapters** i zaznacz tylko fizyczną kartę sieciową, której używasz. Mój
   komputer korzysta z Wi-Fi, więc zostawiam tylko **Realtek 8822CE Wireless LAN 802.11ac PCI-E
   NIC**. U ciebie nazwy będą inne. Kliknij **OK**.

    ![Mostek tylko do karty Wi-Fi.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. Kliknij **OK** i uruchom maszynę wirtualną.

## Zainstaluj oprogramowanie robota i podłącz urządzenia USB

Przejdź do rozdziału 8, aby zainstalować Arduino, Dockera i ROS 2, wykonując każde polecenie
wewnątrz maszyny wirtualnej.

Gdy podłączysz urządzenie USB, na przykład płytkę ESP32 robota, VMware zapyta, czy połączyć je
z Windows (hostem), czy z maszyną wirtualną.

![Połącz mostek USB-UART CP2102 z ESP32 z hostem albo z maszyną wirtualną.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host**, jeśli Arduino IDE działa w Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`), jeśli Arduino IDE działa w maszynie
  wirtualnej.

Nie zaznaczaj **Remember my choice and do not ask again**, dopóki nie masz pewności.
