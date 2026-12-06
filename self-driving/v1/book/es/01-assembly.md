# 1. Ensambla el robot

Video (en inglés): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Conectarás los motores a la placa controladora BDC-30P, armarás el chasis, colocarás el ESP32, el
portapilas y el LiDAR, y conectarás el ESP32 a tu computadora. Todavía no necesitas software. El
ensamblaje lleva alrededor de una hora una vez que conoces los pasos; calcula más tiempo para tu
primer montaje.

![El robot terminado: ESP32, motores N20 y LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    El video muestra las instrucciones de febrero de 2025. Los recuadros "Desde que se grabó el video"
    añaden correcciones posteriores de la guía de puesta en marcha y solución de problemas
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## Qué trae el kit y qué herramientas necesitas

Extiende todo sobre la mesa antes de empezar:

- **Base** (redonda, blanca).
- **Postes de la placa** (4) y **postes del LiDAR** (4).
- **Soportes del rodillo** (2), el **rodillo** y su **eje metálico**.
- **Abrazaderas del motor** (2) y dos **motorreductores N20 con encoders**.
- **Ruedas** (2) y **neumáticos** (2).
- **Cables de motor** (2): un conector en un extremo y cables sueltos en el otro.
- **Placa controladora BDC-30P** (de código abierto).
- **Módulo de desarrollo Maker's Pet ESP32-E de 30 pines**, compatible con el ESP32 DOIT DevKit v1 original de 30 pines.
- **LiDAR LDROBOT LD14P** y su **cable adaptador**.
- **Aro del LiDAR** (el anillo blanco que sujeta el LiDAR).
- **Portapilas** para 6 pilas AA.
- **Tornillos M3** de dos tipos: los *avellanados* (cabeza plana) van en la parte inferior de la
  base; los *de cabeza redonda hexagonal* van en todos los demás lugares.

Herramientas:

- Un destornillador Phillips para los tornillos avellanados y las borneras de tornillo (uno eléctrico es opcional).
- Una llave hexagonal o una punta hexagonal para los tornillos de cabeza redonda hexagonal.
- Un pelacables.
- Un cable USB para el ESP32.

![El kit extendido sobre la mesa.](yt:6GtjAB19GP8@0:16)

!!! tip "Imprimir las piezas tú mismo"
    Las piezas de plástico son de código abierto. El apéndice D enumera los archivos de impresión y
    el único ajuste del slicer que importa.

## Conecta los cables de los motores a la placa

Conecta primero las borneras de tornillo, mientras tienes la placa suelta en la mano.

1. Afloja por completo todas las borneras de la placa.

![Abre por completo todas las borneras.](frames/open_up_all_terminals.jpg)

2. Pela 8–10 mm de aislante de un cable del motor.
3. Dobla los hilos desnudos hacia atrás sobre el aislante. El extremo más grueso sujeta mejor.
4. Inserta el cable con los hilos desnudos hacia **arriba** y aprieta el tornillo.

<div class="pair" markdown="1">
![Inserta el cable con el metal arriba.](yt:6GtjAB19GP8@0:31)
![Aprieta el tornillo de la bornera.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Conecta el resto de la misma manera, un cable de motor por cada bornera de motor. Tira suavemente de cada cable para comprobar que queda sujeto.

<div class="keep" markdown="1">
Las dos borneras de motor usan el mismo orden:

| Borne | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Color del cable | rojo | blanco | azul | verde | amarillo | negro |
</div>

!!! note
    Estos son los colores de los cables que se envían ahora. Los cables de nuevos lotes pueden ser
    distintos; en ese caso, guíate por el orden de los pines del conector y las etiquetas de los
    bornes en la placa.

![Los dos cables de motor conectados.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Una bornera de tornillo floja es la causa más común de un motor que "no funciona", a menudo
    porque el extremo pelado es demasiado corto. Si tienes dudas, pela más de 8–10 mm (consulta
    [Solución de problemas](#troubleshooting-tips)).

## Arma el chasis

### Postes

1. Fija los cuatro **postes de la placa**, los postes más cortos, a la base con **tornillos M3 avellanados**. Orienta
   la pestaña de cada poste como se muestra: sujeta el poste y su pestaña con la mano y gíralo con cuidado hasta su posición.

<div class="pair" markdown="1">
![Fija los postes de la placa.](frames/attach_board_posts_process.jpg)
![Los cuatro postes de la placa en su lugar.](frames/attach_board_posts_result.jpg)
</div>

2. Fija los cuatro **postes del LiDAR**, más largos, de la misma manera, orientados como se muestra.

<div class="pair" markdown="1">
![Fija los postes del LiDAR.](frames/attach_lidar_posts_process.jpg)
![Postes de la placa y del LiDAR en su lugar, orientados como se muestra.](frames/attach_lidar_posts_result.jpg)
</div>

### Rodillo

1. Fija los dos **soportes del rodillo** en la parte trasera de la base con **tornillos M3 de cabeza redonda hexagonal**, un poco flojos.

<div class="pair" markdown="1">
![Fija los soportes del rodillo.](frames/attach_caster_mounts_process.jpg)
![Soportes del rodillo en su lugar.](frames/attach_caster_mounts_result.jpg)
</div>

2. Pasa el eje metálico a través del rodillo.
3. Coloca los extremos del eje en los dos soportes del rodillo.
4. Aprieta los tornillos de los soportes del rodillo.
5. Presiona el rodillo contra la mesa y mueve la base hacia adelante y hacia atrás hasta que gire libremente.

<div class="pair" markdown="1">
![Pasa el eje a través del rodillo.](frames/insert_roller_shaft_process.jpg)
![Coloca los extremos del eje en los soportes del rodillo.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Rodillo en su lugar, vista inferior.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Aprieta los tornillos de los soportes del rodillo.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Haz rodar la base para soltar el rodillo.](frames/loosen_the_roller_process.jpg)
![Postes y rodillo en su lugar, vista superior.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motores

1. Inserta cada motor en su abrazadera, con la cara frontal al ras de la abrazadera.
2. Fija cada motor a la base con **tres tornillos M3 avellanados**, con los ejes hacia afuera.
3. No los aprietes demasiado; puede doblarse la base de plástico.

<div class="pair" markdown="1">
![Inserta el motor en la abrazadera del motor.](yt:6GtjAB19GP8@1:42)
![Atornilla el motor a la base; no aprietes demasiado.](yt:6GtjAB19GP8@2:05)
</div>

![Los dos motores montados, con los ejes hacia afuera.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Desde que se grabó el video"
    Comprueba que ninguna pestaña de los postes de la placa toque un motor. Un poste que presiona un
    motor puede bloquearlo, y un motor bloqueado puede quemarse al recibir corriente. Si alguno lo
    toca, gira el poste para apartar su pestaña.

![Asegúrate de que la pestaña del poste de la placa no toque el motor.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Desde que se grabó el video"
    El plástico doblado, incluida la base, puede rozar los engranajes del motor o el disco del
    encoder, atascar el motor y quemarlo. Aprieta los tornillos del motor solo hasta que queden firmes.

### Ruedas

1. Asegúrate de que cada rueda esté libre de suciedad.
2. Presiona un neumático en la ranura de cada rueda en todo su contorno.

<div class="pair" markdown="1">
![Coloca el neumático en la rueda.](frames/attach_tire_process.jpg)
![Presiona el neumático en la ranura con los dedos.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Busca la parte plana del eje del motor y la parte plana correspondiente en el buje de la rueda.

<div class="pair" markdown="1">
![La parte plana del eje del motor.](frames/motor_shaft_flat_being_pointed_out.jpg)
![La parte plana del buje de la rueda.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Alinea las partes planas y presiona la rueda a fondo sobre el eje con ambas manos.
5. Gira cada rueda con la mano para comprobar que no roza.

![Presiona la rueda a fondo sobre el eje con ambas manos. Comprueba que la rueda gire.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Desde que se grabó el video"
    La arenilla o las virutas de plástico en la caja reductora pueden trabar los engranajes y quemar
    el motor. Por eso primero limpias las ruedas y los bujes.

## Monta la placa

1. Alinea el conector de cada cable de motor con el conector de la parte trasera del motor y presiónalo suavemente. Si no entra, revisa la alineación en lugar de forzarlo.

<div class="pair" markdown="1">
![Alinea el conector con el receptáculo del motor.](frames/align_plug_with_the_motors_receptacle.jpg)
![Presiona el conector suavemente.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Pasa los cables por debajo de la placa y dobla suavemente los cables hacia abajo en los conectores de los motores.

![Pasa los cables por debajo de la placa. Dobla suavemente los cables hacia abajo en los conectores de los motores.](yt:6GtjAB19GP8@2:50)

3. Fija la placa a los postes con **cuatro tornillos M3 de cabeza redonda hexagonal**.

![Fija la placa a los postes.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Antes de enchufar cada cable, revisa el conector del motor: su carcasa de plástico puede
    deslizarse hacia arriba y salirse de los pines. Consulta [Solución de problemas](#troubleshooting-tips).

## Conecta el portapilas

1. Conecta los cables del portapilas a la bornera de tornillo `+BAT`, `GND`, `ExtVmot`: rojo a `+BAT`, negro a `GND`.
2. Comprueba la polaridad **antes** de encender. La polaridad invertida quemará la placa.
3. Esta vez, **no** dobles hacia atrás los conductores pelados; insértalos rectos.

![Cables del portapilas en la bornera de tornillo: rojo a +BAT, negro a GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Inserta el módulo ESP32

Enchufa el **módulo de desarrollo Maker's Pet ESP32-E de 30 pines** en el zócalo de la placa con su
conector USB hacia las **borneras de tornillo del portapilas**. Compruébalo antes de presionarlo a
fondo: al revés, recibe la alimentación en los pines equivocados.

![Inserta el módulo ESP32. Comprueba la orientación.](frames/check_the_module_orientation.jpg)

!!! note
    Pruebo y doy soporte al kit con el Maker's Pet ESP32-E, que es compatible con el ESP32 DOIT
    DevKit v1 original de 30 pines. Los clones de otros fabricantes podrían funcionar, pero no tienen
    soporte.

## Prepara el LiDAR

1. Fija el **aro del LiDAR** al LiDAR con **tres tornillos M3 de cabeza redonda hexagonal**, sin dejar huecos.

<div class="pair" markdown="1">
![Fija el aro del LiDAR.](frames/attach_lidar_skirt.jpg)
![Sin huecos entre el aro y el LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Pilas

1. Asegúrate de que el interruptor de encendido de la placa esté en **OFF**.
2. Coloca 6 pilas AA en el portapilas y ponlo sobre la base como se muestra.

<div class="pair" markdown="1">
![Asegúrate de que el interruptor de encendido esté en OFF.](frames/make_sure_power_switch_is_off.jpg)
![Coloca el portapilas.](frames/place_the_battery.jpg)
</div>

!!! update "Desde que se grabó el video: modificación con portabaterías 18650 recargables"
    La BDC-30P está diseñada para pilas **alcalinas no recargables** (6 × AA) y no tiene protección
    para celdas recargables, que pueden ser peligrosas si se manipulan mal. **Usar baterías
    recargables es bajo tu propio riesgo.**

    Si aun así usas un portabaterías 18650 de 2 celdas (cabe en la base de 120 mm):

    - Usa solo celdas **protegidas** (protección contra cortocircuito, sobrecorriente, sobrecarga y sobredescarga), conectadas **en serie**.
    - Carga las celdas fuera del portabaterías, en tu propio cargador.
    - Elige celdas especificadas para unos 3 A continuos y 5 A de pico.
    - Monta los postes traseros en los **orificios libres exteriores** de la base.
    - Monta el tope del portabaterías detrás de la batería en los dos orificios libres, con dos tornillos M3 avellanados.
    - Usa el **aro del LiDAR más ancho** que corresponde a las nuevas posiciones de los postes traseros.

![La modificación con portabaterías 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Conecta el LiDAR

1. Conecta los cables del cable adaptador del LiDAR al conector `LIDAR` de la placa:

    | Pin del conector | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Color del cable | negro | amarillo | rojo | verde |

    Los cables de nuevos lotes pueden usar otros colores; guíate por las etiquetas de los pines.

![Conecta los cables del LiDAR a la placa.](frames/connect_lidar_wires.jpg)

2. Alinea el conector con el conector del LiDAR y empújalo suavemente hasta que haga clic.
3. Acomoda los cables con cuidado y coloca el LiDAR en el robot.

<div class="pair" markdown="1">
![Alinea el conector y empújalo suavemente hasta que haga clic.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Acomoda los cables y coloca el LiDAR.](frames/fold_wires_and_place_lidar.jpg)
</div>

No fijes el LiDAR en su lugar hasta después de subir el firmware.


## Conecta el robot a tu computadora

Deja el LiDAR con cuidado a un lado sobre la mesa, todavía conectado a la placa, para llegar al
conector USB del ESP32-E. Conecta el ESP32 a tu computadora con un cable USB. El robot está listo
para subir el firmware.

![¡Listo para subir el firmware!](yt:6GtjAB19GP8@4:32)

!!! tip
    Si tu computadora no detecta el ESP32, prueba con otro cable USB. Algunos solo transmiten energía.

## Consejos para solucionar problemas {: #troubleshooting-tips }

**Falla una conexión de una bornera de tornillo.** Por lo general, el extremo pelado es demasiado
corto. Pélalo todavía más largo que en el video.

![Pela los cables todavía más largos que en el video.](frames/even_longer_than_shown.jpg)

**Un tornillo no se sujeta en el plástico.** Al apretarlo demasiado se barrió la rosca. Mete una
astilla de madera pequeña en el orificio y vuelve a atornillar.

![Inserta una astilla de madera para reparar la rosca.](frames/insert_a_splinter_to_fix_thread.jpg)

**La carcasa del conector del motor se deslizó hacia arriba.** La carcasa de plástico puede
deslizarse hacia arriba y salirse de los pines del conector. Vuelve a presionarla a fondo antes de
enchufar el cable.

![La carcasa del conector se deslizó por completo hacia arriba; vuelve a presionarla.](frames/slide_connector_housing_up_fully.jpg)

**Un motor funciona y el otro no.** Intercambia las conexiones de los dos motores. Si el problema
cambia de lado, la falla está en el motor (o en su cable); si se queda en el mismo lado, revisa las
borneras de tornillo de ese lado.

![Intercambia las conexiones de los dos motores.](frames/swap_two_motors_connections.jpg)

**Revisa las luces verdes de los encoders.** Con la batería conectada, la placa del encoder de cada
motor debe mostrar una luz verde. Si una está apagada, ese encoder no recibe alimentación: revisa
la batería, el interruptor y las conexiones del motor al cable y del cable a la placa.

![Revisa las luces de los encoders de los motores.](frames/check_motor_encoder_lights.jpg)

!!! update "Desde que se grabó el video: más comprobaciones de los motores según la guía"
    - Ninguna **pestaña de los postes de la placa toca un motor** (consulta *Motores*).
    - El **interruptor de encendido está en ON**, la batería está conectada y no está baja. El LED de alimentación del ESP32 debe encenderse.
    - Los cables de los motores están en las **borneras de tornillo correctas**, ninguno roto ni flojo.
    - **No hay suciedad en la caja reductora**; puede trabar los engranajes y quemar el motor.
    - **Los tornillos del motor no están demasiado apretados**; el plástico doblado puede engancharse en los engranajes o el disco del encoder.
    - Gira suavemente el imán para hacer girar el eje central del motor. Debe girar libremente; si no lo hace, el motor o su caja reductora pueden estar trabados.
    - Los sensores del encoder pueden doblarse y tocar la rueda del encoder. Enderézalos con cuidado y comprueba que el imán del encoder gire libremente.
    - Ningún cable roza el imán del encoder de un motor.

    Las comprobaciones que requieren el firmware y ROS2 en funcionamiento, como un motor que solo
    gira a máxima velocidad o en un solo sentido, están en el capítulo de puesta en marcha.

!!! update "Desde que se grabó el video: batería conectada pero sin alimentación"
    - Revisa el interruptor ON/OFF de la placa.
    - Comprueba que los cables de la batería estén en los bornes correctos y hagan buen contacto; mide el voltaje en la bornera de alimentación de la placa.
    - Comprueba la **polaridad**. La polaridad invertida quemará la placa.
    - Comprueba que las pilas hagan buen contacto en el portapilas (mueve las que estén apretadas) y mide cada una.

A continuación, instala el software y sube el firmware.

![El robot terminado. ¡Feliz construcción!](frames/the_finished_robot.jpg)
