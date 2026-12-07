# Apêndice D. Imprima em 3D as peças do robô

As peças de plástico do robô são de código aberto. Se você tem uma impressora 3D, pode imprimi-las em
vez de comprá-las. A eletrônica, os motores e os parafusos continuam vindo do kit de montagem ou de
outras fontes.

## Baixe os arquivos

Baixe os arquivos na seção "Download Files for 3D Printing" do guia de montagem em
[makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/). Essa página sempre
tem as versões mais recentes:

- **Arquivos 3MF** da base, dos aros do LiDAR, dos pilares do LiDAR, dos pilares da placa, do
  rolete, dos suportes do rolete e do batente do suporte de baterias 2S
- **Arquivos 3MF** das rodas
- **Arquivos 3MF** das braçadeiras do motor
- O modelo completo do **Autodesk Fusion 360** (`.f3d`), se você quiser modificar o projeto

A base comporta o módulo de desenvolvimento Maker's Pet ESP32-E.

## Filamento

Imprima as peças em **PETG**. PLA também funciona, mas amolece a uma temperatura bem mais baixa: um
robô de PLA deixado no sol, ou dentro de um carro quente, pode empenar ou derreter.

## Configurações do slicer

No seu slicer (fatiador), ajuste **Seam Position** (posição da costura) para **Random** no
**rolete** e nas **rodas**. Com a costura alinhada, o rolete faz um "toc" ritmado ao rolar e as
rodas fazem o robô balançar um pouco.

## Peças que você não imprime

Da lista do kit de montagem no capítulo 1, estas não são impressas:

- Placa controladora BDC-30P e módulo de desenvolvimento Maker's Pet ESP32-E de 30 pinos
- LiDAR LDROBOT LD14P e seu cabo adaptador
- Dois motorredutores N20 com encoders e dois cabos de motor
- Dois pneus e o eixo metálico do rolete
- Suporte para 6 pilhas AA
- Parafusos M3: escareados e de cabeça abaulada (allen)

## Opcional: modificação com suporte de baterias 18650

A modificação 2×18650 usa duas peças impressas do mesmo conjunto de arquivos: o **batente do
suporte de baterias** e o **aro do LiDAR mais largo**. O capítulo 1 mostra como montá-la, com os
avisos de segurança para células recarregáveis.
