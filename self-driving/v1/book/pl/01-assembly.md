# 1. Zmontuj robota

Wideo (po angielsku): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Podłączysz silniki do płytki sterującej BDC-30P, zmontujesz podwozie, zamontujesz ESP32, baterie
i LiDAR, a na koniec podłączysz ESP32 do komputera. Oprogramowanie nie jest jeszcze potrzebne. Gdy
znasz już kolejne kroki, montaż zajmuje około godziny; przy pierwszej budowie zarezerwuj więcej czasu.

![Gotowy robot: ESP32, silniki N20 i LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    Film pokazuje instrukcję z lutego 2025. Ramki „Od czasu nagrania filmu” dodają późniejsze
    poprawki z przewodnika po uruchomieniu i rozwiązywaniu problemów
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Zawartość zestawu i potrzebne narzędzia

Zanim zaczniesz, rozłóż wszystko na stole:

- **Podstawa** (okrągła, biała).
- **Dystanse płytki** (4) i **dystanse LiDAR-u** (4).
- **Uchwyty rolki** (2), **rolka** i jej **metalowa oś**.
- **Obejmy silników** (2) i dwa **silniki N20 z przekładnią i enkoderami**.
- **Koła** (2) i **opony** (2).
- **Kable silników** (2): z jednej strony wtyczka, z drugiej luźne przewody.
- **Płytka sterująca BDC-30P** (open source).
- **30-pinowy moduł deweloperski Maker's Pet ESP32-E**, zgodny z oryginalnym 30-pinowym ESP32 DOIT DevKit v1.
- **LiDAR LDROBOT LD14P** i jego **kabel przejściowy**.
- **Pierścień LiDAR-u** (biały pierścień, w którym osadzony jest LiDAR).
- **Koszyk na baterie** na 6 baterii AA.
- **Śruby M3** dwóch rodzajów: *śruby z łbem stożkowym* (płaski łeb) idą od spodu podstawy;
  *śruby z łbem półkulistym z gniazdem sześciokątnym* (zaokrąglony łeb) idą wszędzie indziej.

Narzędzia:

- Śrubokręt krzyżakowy do śrub z łbem stożkowym i złączy śrubowych (elektryczny jest opcjonalny).
- Klucz imbusowy lub bit imbusowy do śrub z łbem półkulistym.
- Ściągacz izolacji.
- Kabel USB do ESP32.

![Rozłożony zestaw.](yt:6GtjAB19GP8@0:16)

!!! tip "Samodzielny druk części"
    Części z tworzywa są open source. W dodatku D znajdziesz pliki do druku i jedyne ustawienie
    slicera, które ma znaczenie.

## Podłącz przewody silników do płytki

Najpierw podłącz przewody do złączy śrubowych, dopóki płytka jest luźna i możesz ją trzymać w ręce.

1. Odkręć do końca wszystkie złącza śrubowe na płytce.

![Odkręć do końca wszystkie złącza.](frames/open_up_all_terminals.jpg)

2. Zdejmij 8–10 mm izolacji z przewodu silnika.
3. Zagnij odsłonięte druciki do tyłu, na izolację. Grubszy koniec lepiej się trzyma.
4. Włóż przewód odsłoniętymi drucikami **do góry** i dokręć śrubę.

<div class="pair" markdown="1">
![Włóż przewód metalem do góry.](yt:6GtjAB19GP8@0:31)
![Dokręć śrubę złącza.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Podłącz pozostałe przewody tak samo, jeden kabel silnika na każdą listwę złącz silnika. Pociągnij delikatnie każdy przewód, aby sprawdzić, czy się trzyma.

<div class="keep" markdown="1">
Obie listwy złącz silników mają tę samą kolejność:

| Złącze | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Kolor przewodu | czerwony | biały | niebieski | zielony | żółty | czarny |
</div>

!!! note
    To kolory kabli, które są teraz wysyłane. Kable z nowych dostaw mogą się różnić; wtedy kieruj
    się kolejnością pinów na wtyczce i opisami złączy na płytce.

![Oba kable silników podłączone.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Luźne złącze śrubowe to najczęstsza przyczyna silnika, który „nie działa”, często dlatego, że
    odizolowany koniec jest za krótki. W razie wątpliwości zdejmij więcej niż 8–10 mm izolacji (zob.
    [Rozwiązywanie problemów](#troubleshooting-tips)).

## Zbuduj podwozie

### Dystanse

1. Przykręć cztery **dystanse płytki**, czyli krótsze dystanse, do podstawy **śrubami M3 z łbem stożkowym**. Ustaw
   występ każdego dystansu jak na zdjęciu: chwyć dystans i jego występ palcami i ostrożnie obróć go na miejsce.

<div class="pair" markdown="1">
![Przykręć dystanse płytki.](frames/attach_board_posts_process.jpg)
![Wszystkie cztery dystanse płytki na miejscu.](frames/attach_board_posts_result.jpg)
</div>

2. W ten sam sposób przykręć cztery dłuższe **dystanse LiDAR-u**, ustawione jak na zdjęciu.

<div class="pair" markdown="1">
![Przykręć dystanse LiDAR-u.](frames/attach_lidar_posts_process.jpg)
![Dystanse płytki i LiDAR-u na miejscu, ustawione jak na zdjęciu.](frames/attach_lidar_posts_result.jpg)
</div>

### Rolka podporowa

1. Przykręć dwa **uchwyty rolki** z tyłu podstawy **śrubami M3 z łbem półkulistym**, zostawiając je lekko luźne.

<div class="pair" markdown="1">
![Przykręć uchwyty rolki.](frames/attach_caster_mounts_process.jpg)
![Uchwyty rolki na miejscu.](frames/attach_caster_mounts_result.jpg)
</div>

2. Przełóż metalową oś przez rolkę.
3. Włóż końce osi w oba uchwyty rolki.
4. Dokręć śruby uchwytów rolki.
5. Dociśnij rolkę do stołu i przesuwaj podstawę w przód i w tył, aż rolka zacznie się swobodnie obracać.

<div class="pair" markdown="1">
![Przełóż oś przez rolkę.](frames/insert_roller_shaft_process.jpg)
![Włóż końce osi w uchwyty rolki.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Rolka na miejscu, widok od spodu.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Dokręć śruby uchwytów rolki.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Przesuwaj podstawę, aby rolka się rozruszała.](frames/loosen_the_roller_process.jpg)
![Dystanse i rolka na miejscu, widok z góry.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Silniki

1. Włóż każdy silnik do jego obejmy, tak aby przednia ścianka silnika zrównała się z obejmą.
2. Przykręć każdy silnik do podstawy **trzema śrubami M3 z łbem stożkowym**, osiami na zewnątrz.
3. Nie dokręcaj za mocno; możesz wygiąć plastikową podstawę.

<div class="pair" markdown="1">
![Włóż silnik do obejmy.](yt:6GtjAB19GP8@1:42)
![Przykręć silnik do podstawy; nie dokręcaj za mocno.](yt:6GtjAB19GP8@2:05)
</div>

![Oba silniki zamontowane, osie skierowane na zewnątrz.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Od czasu nagrania filmu"
    Sprawdź, czy żaden występ dystansu płytki nie dotyka silnika. Dystans, który naciska na silnik,
    może go zablokować, a zablokowany silnik może się spalić po włączeniu zasilania. Jeśli tak
    jest, obróć dystans, aby odwrócić jego występ.

![Upewnij się, że występ dystansu płytki nie dotyka silnika.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Od czasu nagrania filmu"
    Wygięty plastik, także podstawa, może ocierać o koła zębate silnika lub tarczę enkodera,
    zatrzymać silnik i go spalić. Dokręcaj śruby silników tylko do lekkiego oporu.

### Koła

1. Upewnij się, że na kołach nie ma zanieczyszczeń.
2. Wciśnij oponę w rowek każdego koła na całym obwodzie.

<div class="pair" markdown="1">
![Załóż oponę na koło.](frames/attach_tire_process.jpg)
![Wciśnij oponę w rowek palcami.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Znajdź spłaszczenie na osi silnika i pasujące spłaszczenie w piaście koła.

<div class="pair" markdown="1">
![Spłaszczenie na osi silnika.](frames/motor_shaft_flat_being_pointed_out.jpg)
![Spłaszczenie w piaście koła.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Dopasuj spłaszczenia i wciśnij koło do końca na oś obiema rękami.
5. Obróć każde koło ręką i sprawdź, czy nic nie ociera.

![Wciśnij koło do końca na oś obiema rękami. Sprawdź, czy koło się obraca.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Od czasu nagrania filmu"
    Piasek lub wiórki plastiku w przekładni mogą zablokować koła zębate i spalić silnik. Dlatego
    najpierw czyścisz koła i piasty.

## Zamontuj płytkę

1. Dopasuj wtyczkę każdego kabla silnika do złącza z tyłu silnika i delikatnie ją wciśnij. Jeśli nie wchodzi, sprawdź ustawienie zamiast wciskać na siłę.

<div class="pair" markdown="1">
![Dopasuj wtyczkę do gniazda silnika.](frames/align_plug_with_the_motors_receptacle.jpg)
![Delikatnie wciśnij wtyczkę.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Poprowadź kable pod płytką i delikatnie zegnij przewody w dół przy wtyczkach silników.

![Poprowadź kable pod płytką. Delikatnie zegnij przewody w dół przy wtyczkach silników.](yt:6GtjAB19GP8@2:50)

3. Przykręć płytkę do dystansów **czterema śrubami M3 z łbem półkulistym**.

![Przykręć płytkę do dystansów.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Zanim podłączysz kabel, sprawdź złącze silnika: jego plastikowa obudowa może zsunąć się
    w górę z pinów. Zob. [Rozwiązywanie problemów](#troubleshooting-tips).

## Podłącz baterie

1. Podłącz przewody koszyka na baterie do złącza śrubowego `+BAT`, `GND`, `ExtVmot`: czerwony do `+BAT`, czarny do `GND`.
2. Sprawdź biegunowość **przed** włączeniem. Odwrotna biegunowość spali płytkę.
3. Tym razem **nie** zaginaj odizolowanych końcówek; włóż je prosto.

![Przewody baterii w złączu śrubowym: czerwony do +BAT, czarny do GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Włóż moduł ESP32

Włóż **30-pinowy moduł deweloperski Maker's Pet ESP32-E** w gniazdo płytki, złączem USB w stronę
**złącza śrubowego baterii**. Sprawdź to, zanim wciśniesz go do końca: odwrócony dostanie
zasilanie na niewłaściwe piny.

![Włóż moduł ESP32. Sprawdź ustawienie.](frames/check_the_module_orientation.jpg)

!!! note
    Testuję i wspieram zestaw z modułem Maker's Pet ESP32-E, zgodnym z oryginalnym 30-pinowym
    ESP32 DOIT DevKit v1. Klony innych producentów mogą działać, ale nie są wspierane.

## Przygotuj LiDAR

1. Przykręć **pierścień LiDAR-u** do LiDAR-u **trzema śrubami M3 z łbem półkulistym**, bez szczelin.

<div class="pair" markdown="1">
![Przykręć pierścień LiDAR-u.](frames/attach_lidar_skirt.jpg)
![Bez szczelin między pierścieniem a LiDAR-em.](yt:6GtjAB19GP8@3:40.5)
</div>

## Baterie

1. Upewnij się, że włącznik zasilania na płytce jest w pozycji **OFF**.
2. Włóż 6 baterii AA do koszyka i połóż go na podstawie jak na zdjęciu.

<div class="pair" markdown="1">
![Upewnij się, że włącznik zasilania jest w pozycji OFF.](frames/make_sure_power_switch_is_off.jpg)
![Połóż koszyk na baterie.](frames/place_the_battery.jpg)
</div>

!!! update "Od czasu nagrania filmu: przeróbka na koszyk na ogniwa 18650"
    Płytka BDC-30P jest przeznaczona do **jednorazowych baterii alkalicznych** (6 × AA) i nie ma
    zabezpieczeń dla ogniw akumulatorowych, które przy niewłaściwym obchodzeniu się mogą być
    niebezpieczne. **Używasz ogniw akumulatorowych na własne ryzyko.**

    Jeśli mimo to używasz koszyka na dwa ogniwa 18650 (mieści się na podstawie 120 mm):

    - Używaj wyłącznie ogniw **z zabezpieczeniem** (przed zwarciem, przeciążeniem prądowym, przeładowaniem i nadmiernym rozładowaniem), połączonych **szeregowo**.
    - Ładuj ogniwa poza koszykiem, we własnej ładowarce.
    - Wybierz ogniwa o prądzie ciągłym około 3 A i szczytowym 5 A.
    - Zamontuj tylne dystanse w **zewnętrznych zapasowych otworach** podstawy.
    - Zamontuj ogranicznik koszyka za koszykiem w dwóch zapasowych otworach, dwiema śrubami M3 z łbem stożkowym.
    - Użyj **szerszego pierścienia LiDAR-u**, dopasowanego do nowego położenia tylnych dystansów.

![Przeróbka na koszyk na ogniwa 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Podłącz LiDAR

1. Podłącz przewody kabla przejściowego LiDAR-u do złącza `LIDAR` na płytce:

    | Pin złącza | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Kolor przewodu | czarny | żółty | czerwony | zielony |

    Kable z nowych dostaw mogą mieć inne kolory; kieruj się opisami pinów.

![Podłącz przewody LiDAR-u do płytki.](frames/connect_lidar_wires.jpg)

2. Dopasuj wtyczkę do złącza LiDAR-u i delikatnie ją wciśnij, aż kliknie.
3. Starannie złóż przewody i połóż LiDAR na robocie.

<div class="pair" markdown="1">
![Dopasuj wtyczkę i delikatnie ją wciśnij, aż kliknie.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Złóż przewody i połóż LiDAR.](frames/fold_wires_and_place_lidar.jpg)
</div>

Nie mocuj LiDAR-u na stałe przed wgraniem firmware'u.


## Podłącz robota do komputera

Ostrożnie odłóż LiDAR na stół obok, nadal podłączony do płytki, aby dostać się do złącza USB
modułu ESP32-E. Podłącz ESP32 do komputera kablem USB. Robot jest gotowy do wgrania firmware'u.

![Gotowe do wgrania firmware'u!](yt:6GtjAB19GP8@4:32)

!!! tip
    Jeśli komputer nie widzi ESP32, spróbuj innego kabla USB. Niektóre służą tylko do zasilania.

## Rozwiązywanie problemów {: #troubleshooting-tips }

**Połączenie w złączu śrubowym nie działa.** Zwykle odizolowany koniec jest za krótki. Zdejmij
jeszcze więcej izolacji niż na filmie.

![Zdejmij jeszcze więcej izolacji niż na filmie.](frames/even_longer_than_shown.jpg)

**Śruba nie trzyma się w plastiku.** Zbyt mocne dokręcenie zerwało gwint. Wciśnij do otworu małą
drzazgę drewna i wkręć śrubę ponownie.

![Włóż drzazgę, aby naprawić gwint.](frames/insert_a_splinter_to_fix_thread.jpg)

**Obudowa złącza silnika zsunęła się w górę.** Plastikowa obudowa może zsunąć się w górę z pinów
złącza. Przed podłączeniem kabla dociśnij ją z powrotem do końca.

![Obudowa złącza zsunęła się całkiem w górę; dociśnij ją z powrotem.](frames/slide_connector_housing_up_fully.jpg)

**Jeden silnik działa, drugi nie.** Zamień połączenia obu silników. Jeśli problem przeniesie się
na drugą stronę, winny jest silnik (lub jego kabel); jeśli zostanie po tej samej stronie, sprawdź
złącza śrubowe po tej stronie.

![Zamień połączenia obu silników.](frames/swap_two_motors_connections.jpg)

**Sprawdź zielone diody enkoderów.** Przy włączonych bateriach płytka enkodera każdego silnika
powinna świecić na zielono. Jeśli któraś nie świeci, ten enkoder nie ma zasilania: sprawdź
baterie, włącznik oraz połączenia silnik–kabel i kabel–płytka.

![Sprawdź diody enkoderów silników.](frames/check_motor_encoder_lights.jpg)

!!! update "Od czasu nagrania filmu: więcej kontroli silników z przewodnika"
    - Żaden **występ dystansu płytki nie dotyka silnika** (zob. *Silniki*).
    - **Włącznik zasilania jest w pozycji ON**, baterie są podłączone i nie są rozładowane. Dioda zasilania ESP32 powinna świecić.
    - Przewody silników są we **właściwych złączach śrubowych**, żaden nie jest przerwany ani luźny.
    - **W przekładni nie ma zanieczyszczeń**; mogą zablokować koła zębate i spalić silnik.
    - **Śruby silników nie są dokręcone za mocno**; wygięty plastik może zahaczać o koła zębate lub tarczę enkodera.
    - Delikatnie obróć magnes, aby obrócić wałek silnika. Powinien obracać się swobodnie; jeśli nie, silnik lub jego przekładnia mogą być zablokowane.
    - Czujniki enkodera mogą się wygiąć i dotykać koła enkodera. Ostrożnie odegnij je z powrotem i sprawdź, czy magnes enkodera obraca się swobodnie.
    - Żaden kabel nie ociera o magnes enkodera silnika.

    Kontrole wymagające działającego firmware'u i ROS2, na przykład silnik, który kręci się tylko
    z pełną prędkością albo tylko w jedną stronę, opisuje rozdział o uruchomieniu.

!!! update "Od czasu nagrania filmu: baterie podłączone, ale brak zasilania"
    - Sprawdź włącznik ON/OFF na płytce.
    - Sprawdź, czy przewody baterii są we właściwych złączach i mają dobry styk; zmierz napięcie na złączu zasilania płytki.
    - Sprawdź **biegunowość**. Odwrotna biegunowość spali płytkę.
    - Sprawdź, czy baterie mają dobry styk w koszyku (porusz te, które siedzą ciasno), i zmierz każdą z nich.

Teraz zainstaluj oprogramowanie i wgraj firmware.

![Gotowy robot. Powodzenia przy budowie!](frames/the_finished_robot.jpg)
