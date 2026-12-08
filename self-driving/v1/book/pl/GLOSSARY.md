# Wydanie polskie: glosariusz

Jedyne źródło terminów dla `pl/`. Najpierw przeczytaj `../i18n/TRANSLATION.md`, potem ten plik.
Każdy tłumacz trzyma się go dosłownie; jeśli potrzebujesz powtarzającego się terminu, którego tu
nie ma, wybierz go i zgłoś w raporcie.

## Język i styl

- Naturalna polszczyzna, tak jak napisałby ją polski maker lub nauczyciel. Zwracamy się do
  czytelnika na **ty**, kroki w trybie rozkazującym: „Podłącz”, „Otwórz”, „Kliknij”. Autor mówi
  w pierwszej osobie, rodzaj męski („zebrałem”, „polecam”).
- Czytelnik bez określonej płci: unikaj form „zrobiłeś”, „sam”, „gotowy”, gdy da się prosto
  inaczej („Jeśli masz już za sobą podobny zestaw”, „możesz samodzielnie wydrukować”, „Po
  zakończeniu”). Gdzie nie da się tego zrobić naturalnie, użyj formy męskiej, bez „-łeś/-łaś”.
- Zwięźle i jasno, jak w angielskim. Bez dodatkowych wyjaśnień; nie pomijaj faktów, liczb ani
  ostrzeżeń. Krótkie kroki zostają krótkie.
- Cudzysłów w prozie: „…” (dolny i górny). Cytowane angielskie etykiety ekranowe zachowują
  angielskie słowa: sekcja „Download Files for 3D Printing”. W kodzie, poleceniach i wyjściu
  terminala cudzysłowy bez zmian.
- Myślnik w prozie: półpauza ze spacjami ( – ). Nie wstawiaj twardych spacji po jednoliterowych
  spójnikach; zwykłe spacje.
- Liczby, jednostki i kropki dziesiętne jak w angielskim (0.25 m, 2.4 GHz, 2.0.17). Spacja przed
  jednostką (120 mm, 5 min).
- Nagłówki: wielka litera tylko na początku i w nazwach własnych.
- Etykiety ekranowe (menu, przyciski, okna) zostają po angielsku, pogrubione jak w oryginale; przy
  pierwszym użyciu możesz dodać krótkie polskie objaśnienie w nawiasie.
- Odmiana: „LiDAR, LiDAR-u, LiDAR-em” (z łącznikiem), „ESP32” i „WiFi” bez odmiany („do ESP32”,
  „sieć WiFi”, „połącz się z WiFi”), „Docker, Dockera”, „Gazebo” bez odmiany, „RViz” bez odmiany.
- „PC” w prozie to „komputer” („komputer z Windows”, „na komputerze z Ubuntu”); „PC” zostaje
  w nazwach z ekranu i w zwrocie „komputer z ROS 2” (ROS 2 PC).

## Powtarzające się wiersze

| English | Polski |
|---|---|
| `Video: [title](url)` | `Wideo (po angielsku): [title](url)` (tytuł z YouTube bez zmian) |
| `Companion article: [title](url)` | `Artykuł uzupełniający (po angielsku): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "Od czasu nagrania filmu"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "Od czasu nagrania filmu: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Pytanie do Ilii"` |
| Chapter 3 / Chapters 6 and 7 | rozdział 3 / rozdziały 6 i 7, odmieniane: „w rozdziale 3”, „z rozdziału 8”, „w rozdziałach 6 i 7”; wielka litera na początku zdania i w tabeli |
| Appendix B | dodatek B, odmieniany: „w dodatku B”, „z dodatku D”; wielka litera na początku zdania i w tabeli |
| section B.6 | punkt B.6 |
| Happy building! | Powodzenia przy budowie! |
| Tip / Note / Warning (callout words, `edition.txt`) | Wskazówka / Uwaga / Ostrzeżenie |

## Tytuły rozdziałów i dodatków

Używaj ich dokładnie jako nagłówka `# ` każdego pliku i we wszystkich odwołaniach.

| Plik | English | Polski |
|---|---|---|
| (książka) | Build, Program a Self-Driving Robot | Zbuduj i zaprogramuj autonomicznego robota |
| 00-preface.md | About This Book | `# O tej książce` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. Zmontuj robota` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Zainstaluj oprogramowanie na komputerze z Windows` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. Wgraj firmware i uruchom robota` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. Zmapuj pomieszczenie, sterując robotem` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. Pozwól robotowi samodzielnie eksplorować i jeździć` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. Ćwicz w symulacji (bez robota)` |
| 07-programming.md | 7. Program Your Robot | `# 7. Zaprogramuj swojego robota` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Użyj komputera z Ubuntu zamiast Windows` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# Dodatek A. Uruchom Ubuntu w maszynie wirtualnej w systemie Windows` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# Dodatek B. Rozwiązywanie problemów i FAQ` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# Dodatek C. Ściąga` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# Dodatek D. Wydrukuj części robota w 3D` |

Tabela w przedmowie, jak w angielskim, skraca rozdział 6 do „6. Ćwicz w symulacji”.

Nazwy dwóch programów z rozdziału 7: „Face the closest object” → **obróć się do najbliższego
obiektu**, „Follow me” → **podążaj za mną** (nagłówki: „Program 1: obróć się do najbliższego
obiektu”, „Program 2: podążaj za mną”).

## Terminy (używaj konsekwentnie)

| English | Polski |
|---|---|
| Build, Program a Self-Driving Robot (book) | Zbuduj i zaprogramuj autonomicznego robota |
| self-driving robot | robot autonomiczny / autonomiczny robot |
| self-drive / drive itself | jeździć samodzielnie |
| build pack / kit | zestaw do samodzielnego montażu / zestaw |
| board (PCB) / driver board | płytka / płytka sterująca |
| dev kit module (ESP32) | moduł deweloperski |
| screw terminal | złącze śrubowe |
| base plate / base | podstawa |
| board posts / LiDAR posts | dystanse płytki / dystanse LiDAR-u |
| caster roller / caster mounts | rolka podporowa (rolka) / uchwyty rolki |
| motor clamp | obejma silnika |
| wheel / tire | koło / opona |
| LiDAR skirt / wider LiDAR skirt | pierścień LiDAR-u / szerszy pierścień LiDAR-u |
| battery case / AA batteries | koszyk na baterie / baterie AA |
| 18650 cells / battery holder / backstop | ogniwa 18650 / koszyk na ogniwa / ogranicznik koszyka |
| rechargeable cells | ogniwa akumulatorowe |
| power switch | włącznik zasilania |
| countersunk / hex button screws | śruby z łbem stożkowym / śruby z łbem półkulistym z gniazdem sześciokątnym (imbusowe) |
| hex key / hex bit | klucz imbusowy / bit imbusowy |
| screwdriver | śrubokręt |
| wire stripper | ściągacz izolacji |
| hardware (screws, nuts) | śruby i drobne elementy |
| gear motor (N20) | silnik z przekładnią (motoreduktor), „silnik N20 z przekładnią” |
| gearbox | przekładnia |
| connector / plug / connector housing | złącze / wtyczka / obudowa złącza |
| header (pin header on the board) / header pin | złącze (goldpin) / pin złącza |
| header (C/C++ `#include`) | plik nagłówkowy |
| breakout cable (LiDAR) | kabel przejściowy |
| motor cable | kabel silnika |
| encoder | enkoder |
| firmware / sketch / sketch data | firmware / szkic / dane szkicu |
| upload (to the ESP32) | wgrać (wgrywanie) |
| flash (the ESP32) | wgrać firmware, „flashować” dopuszczalne |
| compile | skompilować |
| board package (Arduino) | pakiet płytek |
| toolchain / plugin / sketchbook | toolchain / wtyczka / sketchbook (folder szkiców) |
| Serial Monitor | Serial Monitor (monitor portu szeregowego) przy pierwszym użyciu, potem Serial Monitor |
| COM port / serial port | port COM / port szeregowy |
| baud rate | prędkość transmisji (baud rate) |
| container (Docker) / image | kontener / obraz (obraz Dockera) |
| commit a container | zapisać kontener jako obraz (`docker container commit`) |
| shell / terminal / pane / window | powłoka / terminal / panel / okno |
| X server | serwer X |
| launch (software, a container) | uruchomić |
| shut down | wyłączyć / zamknąć wszystko |
| teleoperation / teleop | teleoperacja (zdalne sterowanie); nazwy pakietów i poleceń `teleop` bez zmian |
| drive (the robot by hand) | sterować (robotem), jeździć |
| map / mapping / to map | mapa / mapowanie / zmapować |
| map your place | zmapować pomieszczenie (lub „dom”, gdy kontekst domowy) |
| frontier exploration | eksploracja granic (frontier exploration) |
| explore | eksplorować |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, Docker, Docker Desktop, WSL2 | bez zmian |
| PC | komputer (zob. „Język i styl”) |
| goal (Nav2) | cel |
| navigation / navigate | nawigacja / nawigować |
| localization | lokalizacja |
| obstacle | przeszkoda |
| inflation radius | promień strefy buforowej (inflation radius) |
| LiDAR scan | skan LiDAR-u |
| simulation / simulated robot | symulacja / symulowany robot |
| troubleshooting | rozwiązywanie problemów |
| FAQ | FAQ (najczęstsze pytania) |
| bring-up / bring up the robot | uruchomienie / uruchomić robota |
| AP mode / hotspot | tryb AP / hotspot (punkt dostępu) |
| client isolation | izolacja klientów |
| activity LED / solid on / blink | dioda aktywności (LED) / świeci światłem ciągłym / miga (wolno, szybko) |
| reset (EN) button / BOOT button | przycisk resetu (EN) / przycisk BOOT |
| virtual machine (VM) | maszyna wirtualna (VM) |
| AI assistant | asystent AI |
| AI coding assistant | asystent AI do programowania |
| build guide / build notes | instrukcja montażu / uwagi do montażu |
| support forum | forum wsparcia |
| cheat sheet / command cheat sheets | ściąga / ściągi z poleceniami |
| builders (people who built the kit) | osoby, które zbudowały robota |
| workbench | stół warsztatowy |
| open source | open source |
| fork (a repo) | zrobić forka |
| 3D print (verb) | wydrukować w 3D |
| filament, PLA, PETG, 3MF | bez zmian |
| slicer / seam | slicer / szew |
| tip / warning (in prose) | wskazówka / ostrzeżenie |
| power consumption | pobór prądu |
