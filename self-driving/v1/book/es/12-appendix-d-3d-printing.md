# Apéndice D. Imprime en 3D las piezas del robot

Las piezas de plástico del robot son de código abierto. Si tienes una impresora 3D, puedes
imprimirlas en lugar de comprarlas. La electrónica, los motores y la tornillería siguen viniendo
del kit de montaje o de tus propias fuentes.

## Consigue los archivos

Descarga los archivos de la sección "Download Files for 3D Printing" de la guía de montaje en
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Esa página
siempre tiene las versiones más recientes:

- **Archivos 3MF** de la base, los aros del LiDAR, los postes del LiDAR, los postes de la placa, el
  rodillo, los soportes del rodillo y el tope del portapilas 2S
- **Archivos 3MF** de las ruedas
- **Archivos 3MF** de las abrazaderas del motor
- El modelo completo de **Autodesk Fusion 360** (`.f3d`), si quieres modificar el diseño

La base admite el módulo de desarrollo Maker's Pet ESP32-E.

## Filamento

Imprime las piezas en **PETG**. El PLA también sirve, pero se ablanda a una temperatura mucho más
baja: un robot de PLA que se deja al sol, o dentro de un auto caliente, puede deformarse o
derretirse.

## Ajustes del slicer

En tu slicer, configura **Seam Position** (posición de la costura) en **Random** para el
**rodillo** y las **ruedas**. Con la costura alineada, el rodillo golpea rítmicamente al rodar y
las ruedas hacen que el robot se tambalee ligeramente.

## Piezas que no se imprimen

De la lista del kit de montaje del capítulo 1, estas no se imprimen:

- Placa controladora BDC-30P y módulo de desarrollo Maker's Pet ESP32-E de 30 pines
- LiDAR LDROBOT LD14P y su cable adaptador
- Dos motorreductores N20 con encoders y dos cables de motor
- Dos neumáticos y el eje metálico del rodillo
- Portapilas para 6 pilas AA
- Tornillos M3: avellanados y de cabeza redonda hexagonal

## Opcional: modificación con portapilas 18650

La modificación 2×18650 usa dos piezas impresas del mismo conjunto de archivos: el **tope del
portapilas** y el **aro del LiDAR más ancho**. El capítulo 1 muestra cómo montarla, con las
advertencias de seguridad para celdas recargables.
