# Acerca de este libro

Esta guía paso a paso te lleva de una bolsa de piezas a tu propio robot con LiDAR que hace el mapa
de tu casa y va solo a cualquier punto en el que hagas clic en el mapa. Lo ensamblarás, mapearás tu
casa, lo programarás y dejarás que un asistente de IA lo conduzca. El libro sigue mi curso en video
de Maker's Pet, añade las correcciones y los consejos que reuní de quienes construyeron el robot
después de grabar los videos, y lo pone todo en un solo lugar que puedes leer en tu mesa de trabajo.


## Qué vas a construir

El robot mide unos 120 mm de diámetro. Un microcontrolador ESP32, programado con el Arduino IDE,
mueve dos motorreductores N20 con encoders y lee un sensor de distancia LiDAR giratorio. Por WiFi, el
ESP32 se comunica con ROS 2, el Robot Operating System (sistema operativo para robots), que se ejecuta
en tu PC. ROS 2 hace el trabajo pesado: construye los mapas, calcula dónde está el robot y planifica
una ruta que evita los obstáculos.

Una vez construido, tu robot puede:

- **Hacer el mapa de tu casa completamente solo**, usando SLAM y exploración de fronteras
- **Ir solo** a cualquier lugar que elijas en el mapa, evitando los obstáculos en el camino
- **Conducirse manualmente** desde el teclado de tu PC
- **Mostrar sus lecturas del LiDAR** en vivo en tu pantalla
- **Funcionar en una simulación 3D**, mapeando y navegando por un mundo virtual
- **Reprogramarse** en Python o C++ para cambiar su comportamiento o procesar los datos de sus sensores

![El robot terminado navegando solo, junto al mapa que construye en vivo.](frames/finished_robot_navigating_on_its_own.jpg)

## Qué necesitas

- **Las piezas del robot.** El kit de montaje de Maker's Pet *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*
  (BLD-120MM-PACK) lo incluye todo, incluida la placa controladora BDC-30P, un módulo de desarrollo
  Maker's Pet ESP32-E y un LiDAR LDROBOT LD14P. Si tienes una impresora 3D, puedes imprimir tú mismo
  las piezas de plástico; los archivos de impresión aparecen en el apéndice D.
- **Seis pilas AA alcalinas.**
- **Una PC** con Windows 10/11 o Ubuntu 22.04. La PC ejecuta el "cerebro" del robot, así que una PC
  más rápida da un mapeo y una navegación más fluidos.
- **Una red WiFi de 2.4 GHz** a la que puedan conectarse tanto el robot como la PC. El ESP32 no puede
  usar 5 GHz.
- **Un cable USB de datos** para el ESP32. Algunos cables solo transmiten energía y no funcionarán.
- **Un destornillador pequeño y un pelacables.**

No necesitas experiencia en robótica.

**El hardware es opcional.** Puedes aprender sin un robot físico. El capítulo 6 ejecuta un robot
simulado en un mundo 3D en tu PC, donde lo conduces, haces el mapa de una habitación y lo envías a
objetivos. Los programas del capítulo 7 también funcionan con el robot simulado. Solo necesitas la PC.

**Cuánto tiempo lleva.** Si ya has armado un kit como este, calcula alrededor de una hora para cada
parte: la instalación del software, el ensamblaje y la puesta en marcha. Si es tu primera vez,
reserva un día.

## Cómo está organizado este libro

| Capítulo | Qué haces | Video |
|---|---|---|
| 1. Ensambla el robot | Une las piezas mecánicas y eléctricas | 5 min |
| 2. Instala el software en una PC con Windows | Instala el Arduino IDE, el firmware, WSL2, Docker y un servidor X | 7 min |
| 3. Sube el firmware y pon en marcha el robot | Graba el ESP32, conéctalo a la WiFi y prueba los motores y el LiDAR | 9 min |
| 4. Mapea tu espacio conduciendo el robot | Conduce el robot con el teclado para crear tu primer mapa | 6 min |
| 5. Deja que el robot explore y se conduzca solo | Exploración autónoma y navegación a objetivos | 6 min |
| 6. Practica en simulación | El mismo mapeo y navegación en un simulador 3D, sin hardware | 10 min |
| 7. Programa tu robot | Dos programas en Python (mirar al objeto más cercano, sígueme) y luego deja que un asistente de IA lo conduzca | |
| 8. Usa una PC con Ubuntu | Los capítulos 2 y 3, al estilo Linux | 13 min |
| Apéndice A | Ubuntu en una máquina virtual en Windows | 6 min |
| Apéndice B | Solución de problemas y preguntas frecuentes | |
| Apéndice C | Referencia rápida: comandos, códigos de LED y enlaces | |
| Apéndice D | Impresión 3D de las piezas de plástico del robot | |

<div class="keep" markdown="1">
Elige tu camino:

- **PC con Windows:** capítulos 1 → 2 → 3 → 4 → 5.
- **PC con Ubuntu:** capítulos 1 → 8 → 4 → 5.
- **¿Todavía no tienes el robot?** Instala el software de la PC (capítulo 2 u 8, sin las partes de
  Arduino) y luego pasa directamente a los capítulos 6 y 7.
</div>

Cada capítulo empieza con un enlace a su video. Las ilustraciones son fotogramas de ese video, así
que si un paso no queda claro con una imagen, puedes ver esa parte del video.

<div class="page-break"></div>

## Convenciones

Los comandos que escribes se muestran así:

```
docker container stop makerspet
```

Los comandos que empiezan con `docker` se ejecutan en una ventana de Windows PowerShell (o en una
terminal de Ubuntu); los comandos que empiezan con `ros2` se ejecutan dentro de la terminal Linux
del software del robot, que el capítulo 3 te enseña a abrir.

!!! update "Desde que se grabó el video"
    Los recuadros como este señalan correcciones y añadidos hechos después de publicar los videos.
    Cuando el libro y un video no coincidan, sigue el libro.

!!! tip
    Los consejos facilitan un paso o te evitan un error común.

!!! warning
    Las advertencias protegen tu robot, tus pilas o tu PC. Por favor, no te las saltes.

## Versiones del software

Esta edición se escribió para el firmware Kaia.ai 0.8.0 (ROS 2 Iron), el paquete de placas ESP32
para Arduino 2.0.17 y la imagen de Docker `kaiaai/kaiaai:iron`. También hay una imagen de ROS 2
Jazzy, `kaiaai/kaiaai:jazzy`; consulta el capítulo 8.

<div class="page-break"></div>

## Código abierto y dónde conseguir ayuda

Todo en este proyecto es de código abierto. El software del robot tiene licencia Apache 2.0, así
que puedes hacer un fork y modificarlo libremente; por favor, conserva un reconocimiento.

Si te atascas, consulta primero el apéndice B. Si no cubre tu problema, pregunta en el foro de
soporte en
[github.com/makerspet/support/discussions](https://github.com/makerspet/support/discussions) o en el
[servidor de Discord de Maker's Pet](https://discord.gg/3y2JKz5T25). Las notas de montaje actualizadas
siempre están en
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/).

¡Feliz construcción!
