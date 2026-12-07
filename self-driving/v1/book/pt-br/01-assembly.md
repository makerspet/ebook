# 1. Monte o robô

Vídeo (em inglês): [How to Create a Self-Driving LiDAR Robot with Arduino, ESP32, ROS2](https://youtu.be/6GtjAB19GP8)
{: .video-link }

Você vai ligar os motores à placa controladora BDC-30P, montar o chassi, encaixar o ESP32, as pilhas
e o LiDAR e conectar o ESP32 ao seu computador. Ainda não é preciso nenhum software. A montagem leva
cerca de uma hora quando você já conhece os passos; reserve mais tempo na primeira vez.

![O robô pronto: ESP32, motores N20 e LiDAR.](yt:6GtjAB19GP8@0:05)

!!! note
    O vídeo mostra as instruções de fevereiro de 2025. Os quadros "Desde a gravação do vídeo"
    acrescentam as correções posteriores do guia de inicialização e solução de problemas
    ([makerspet.com/blog/bld-120mm-pack/](https://makerspet.com/blog/bld-120mm-pack/)).

## O que vem no kit e as ferramentas necessárias

Separe tudo antes de começar:

- **Base** (redonda, branca).
- **Pilares da placa** (4) e **pilares do LiDAR** (4).
- **Suportes do rolete** (2), o **rolete** e seu **eixo de metal**.
- **Braçadeiras do motor** (2) e dois **motorredutores N20 com encoders**.
- **Rodas** (2) e **pneus** (2).
- **Cabos do motor** (2): um plugue em uma ponta e fios soltos na outra.
- **Placa controladora BDC-30P** (código aberto).
- **Módulo de desenvolvimento Maker's Pet ESP32-E de 30 pinos**, compatível com o ESP32 DOIT DevKit v1 original de 30 pinos.
- **LiDAR LDROBOT LD14P** e seu **cabo adaptador**.
- **Aro do LiDAR** (o anel branco que segura o LiDAR).
- **Suporte de pilhas** para 6 pilhas AA.
- **Parafusos M3** de dois tipos: os *escareados* (cabeça chata) vão embaixo da base; os de
  *cabeça abaulada (allen)* (cabeça arredondada) vão em todos os outros lugares.

Ferramentas:

- Uma chave Phillips para os parafusos escareados e os bornes com parafuso (uma parafusadeira elétrica é opcional).
- Uma chave allen ou bit allen para os parafusos de cabeça abaulada.
- Um desencapador de fios.
- Um cabo USB para o ESP32.

![O kit separado.](yt:6GtjAB19GP8@0:16)

!!! tip "Imprimindo as peças você mesmo"
    As peças de plástico são de código aberto. O apêndice D lista os arquivos de impressão e a única
    configuração do slicer que importa.

## Conecte os fios dos motores à placa

Ligue primeiro os bornes com parafuso, com a placa ainda solta na mão.

1. Desaperte totalmente todos os bornes da placa.

![Abra totalmente todos os bornes.](frames/open_up_all_terminals.jpg)

2. Desencape 8–10 mm do isolamento de um fio do motor.
3. Dobre os fios desencapados para trás, sobre o isolamento. A ponta mais grossa prende melhor.
4. Insira o fio com os fios desencapados virados para **cima** e aperte o parafuso.

<div class="pair" markdown="1">
![Insira o fio com o metal por cima.](yt:6GtjAB19GP8@0:31)
![Aperte o parafuso do borne.](frames/tighten_the_terminal_screw.jpg)
</div>

5. Conecte o restante da mesma forma, um cabo de motor por bloco de bornes de motor. Puxe cada fio de leve para ver se está firme.

<div class="keep" markdown="1">
Os dois blocos de bornes dos motores usam a mesma ordem:

| Borne | M2 | M1 | GND | ENCA | ENCB | +Venc |
|---|---|---|---|---|---|---|
| Cor do fio | vermelho | branco | azul | verde | amarelo | preto |
</div>

!!! note
    Estas são as cores dos cabos enviados atualmente. Cabos de novos lotes podem ser diferentes; nesse
    caso, siga a ordem dos pinos no plugue e as marcações dos bornes na placa.

![Os dois cabos dos motores ligados.](frames/bdc-30p-with-motor-wires-attached-on-both-sides.jpg)

!!! warning
    Um borne com parafuso frouxo é a causa mais comum de um motor que "não funciona", muitas vezes
    porque a ponta desencapada está curta demais. Na dúvida, desencape mais de 8–10 mm (veja
    [Solução de problemas](#troubleshooting-tips)).

## Monte o chassi

### Pilares

1. Fixe os quatro **pilares da placa**, os pilares mais curtos, na base com **parafusos M3 escareados**. Oriente a
   aba de cada pilar como na imagem: segure o pilar e a aba com a mão e gire com cuidado até encaixar.

<div class="pair" markdown="1">
![Fixe os pilares da placa.](frames/attach_board_posts_process.jpg)
![Os quatro pilares da placa no lugar.](frames/attach_board_posts_result.jpg)
</div>

2. Fixe os quatro **pilares do LiDAR**, mais longos, da mesma forma, orientados como na imagem.

<div class="pair" markdown="1">
![Fixe os pilares do LiDAR.](frames/attach_lidar_posts_process.jpg)
![Pilares da placa e do LiDAR no lugar, orientados como na imagem.](frames/attach_lidar_posts_result.jpg)
</div>

### Rolete

1. Fixe os dois **suportes do rolete** na parte de trás da base com **parafusos M3 de cabeça abaulada**, deixando-os um pouco frouxos.

<div class="pair" markdown="1">
![Fixe os suportes do rolete.](frames/attach_caster_mounts_process.jpg)
![Suportes do rolete no lugar.](frames/attach_caster_mounts_result.jpg)
</div>

2. Passe o eixo de metal pelo rolete.
3. Coloque as pontas do eixo nos dois suportes do rolete.
4. Aperte os parafusos dos suportes do rolete.
5. Pressione o rolete contra a mesa e role a base para a frente e para trás até ele girar livremente.

<div class="pair" markdown="1">
![Passe o eixo pelo rolete.](frames/insert_roller_shaft_process.jpg)
![Coloque as pontas do eixo nos suportes do rolete.](frames/attach_roller_process.jpg)
</div>

<div class="pair" markdown="1">
![Rolete no lugar, vista de baixo.](frames/base_with_pcb_lidar_posts_and_roller_view_from_bottom.jpg)
![Aperte os parafusos dos suportes do rolete.](frames/tighten_caster_screws_process.jpg)
</div>

<div class="pair" markdown="1">
![Role a base para soltar o rolete.](frames/loosen_the_roller_process.jpg)
![Pilares e rolete no lugar, vista de cima.](frames/base_with_pcb_lidar_posts_and_roller_view_from_top.jpg)
</div>

### Motores

1. Insira cada motor na sua braçadeira, com a face frontal rente à braçadeira.
2. Fixe cada motor na base com **três parafusos M3 escareados**, com os eixos virados para fora.
3. Não aperte demais; isso pode entortar a base de plástico.

<div class="pair" markdown="1">
![Insira o motor na braçadeira do motor.](yt:6GtjAB19GP8@1:42)
![Parafuse o motor na base; não aperte demais.](yt:6GtjAB19GP8@2:05)
</div>

![Os dois motores montados, eixos virados para fora.](yt:6GtjAB19GP8@2:08.5)

<div class="keep" markdown="1">
!!! update "Desde a gravação do vídeo"
    Verifique se nenhuma aba dos pilares da placa encosta em um motor. Um pilar pressionando um motor
    pode travá-lo, e um motor travado pode queimar quando ligado. Se isso acontecer, gire o pilar para
    afastar a aba.

![Confira se a aba do pilar da placa não encosta no motor.](https://makerspet.com/wp-content/uploads/2026/04/pcb_post_touches_motor.webp)
</div>

!!! update "Desde a gravação do vídeo"
    Plástico entortado, inclusive a base, pode raspar nas engrenagens ou no disco do encoder do motor,
    travar o motor e queimá-lo. Aperte os parafusos do motor só até ficarem firmes.

### Rodas

1. Verifique se cada roda está livre de sujeira.
2. Encaixe um pneu no sulco de cada roda, em toda a volta.

<div class="pair" markdown="1">
![Coloque o pneu na roda.](frames/attach_tire_process.jpg)
![Pressione o pneu no sulco com os dedos.](frames/press_tire_in_using_your_fingers.jpg)
</div>

3. Encontre a parte chata do eixo do motor e a parte chata correspondente no cubo da roda.

<div class="pair" markdown="1">
![A parte chata do eixo do motor.](frames/motor_shaft_flat_being_pointed_out.jpg)
![A parte chata no cubo da roda.](frames/wheel_shaft_pocket_flat_being_pointed_out.jpg)
</div>

4. Alinhe as partes chatas e pressione a roda até o fim do eixo com as duas mãos.
5. Gire cada roda com a mão para verificar se ela não raspa.

![Pressione a roda até o fim do eixo com as duas mãos. Verifique se a roda gira.](frames/press_wheel_onto_shaft_fully_with_both_hands.jpg)

!!! update "Desde a gravação do vídeo"
    Areia ou rebarbas de plástico na caixa de redução podem travar as engrenagens e queimar o motor.
    É por isso que você limpa as rodas e os cubos antes.

## Monte a placa

1. Alinhe o plugue de cada cabo de motor com o conector na parte de trás do motor e pressione com cuidado. Se não entrar, verifique o alinhamento em vez de forçar.

<div class="pair" markdown="1">
![Alinhe o plugue com o conector do motor.](frames/align_plug_with_the_motors_receptacle.jpg)
![Pressione o plugue com cuidado.](frames/press_plug_into_motor_receptable_gently.jpg)
</div>

2. Passe os cabos por baixo da placa e dobre os fios com cuidado para baixo junto aos plugues dos motores.

![Passe os cabos por baixo da placa. Dobre os fios com cuidado para baixo junto aos plugues dos motores.](yt:6GtjAB19GP8@2:50)

3. Fixe a placa nos pilares com **quatro parafusos M3 de cabeça abaulada**.

![Fixe a placa nos pilares.](frames/attach_board_to_posts_using_screws.jpg)

!!! tip
    Antes de encaixar cada cabo, verifique o conector do motor: a carcaça de plástico pode deslizar
    para cima e sair dos pinos. Veja [Solução de problemas](#troubleshooting-tips).

## Conecte as pilhas

1. Ligue os fios do suporte de pilhas ao borne com parafuso `+BAT`, `GND`, `ExtVmot`: vermelho no `+BAT`, preto no `GND`.
2. Confira a polaridade **antes** de ligar. A polaridade invertida queima a placa.
3. Desta vez, **não** dobre para trás os fios desencapados; insira-os retos.

![Fios das pilhas no borne com parafuso: vermelho no +BAT, preto no GND.](frames/positive_and_negative_battery_wires_attached_to_board_screw_terminals.jpg)


## Insira o módulo ESP32

Encaixe o **módulo de desenvolvimento Maker's Pet ESP32-E de 30 pinos** no soquete da placa, com o
conector USB virado para os **bornes das pilhas**. Confira antes de pressioná-lo até o fim: ao
contrário, ele recebe a alimentação nos pinos errados.

![Insira o módulo ESP32. Confira a orientação.](frames/check_the_module_orientation.jpg)

!!! note
    Eu testo e dou suporte ao kit com o Maker's Pet ESP32-E, que é compatível com o ESP32 DOIT
    DevKit v1 original de 30 pinos. Clones de outros fabricantes podem funcionar, mas não têm suporte.

## Prepare o LiDAR

1. Fixe o **aro do LiDAR** no LiDAR com **três parafusos M3 de cabeça abaulada**, sem deixar folgas.

<div class="pair" markdown="1">
![Fixe o aro do LiDAR.](frames/attach_lidar_skirt.jpg)
![Sem folgas entre o aro e o LiDAR.](yt:6GtjAB19GP8@3:40.5)
</div>

## Pilhas

1. Verifique se a chave liga/desliga da placa está em **OFF** (desligada).
2. Coloque 6 pilhas AA no suporte e posicione-o na base como na imagem.

<div class="pair" markdown="1">
![Verifique se a chave liga/desliga está em OFF.](frames/make_sure_power_switch_is_off.jpg)
![Posicione o suporte de pilhas.](frames/place_the_battery.jpg)
</div>

!!! update "Desde a gravação do vídeo: adaptação para suporte de baterias 18650 recarregáveis"
    A BDC-30P foi projetada para pilhas **alcalinas não recarregáveis** (6 × AA) e não tem proteção
    para células recarregáveis, que podem ser perigosas se mal manuseadas. **O uso de baterias
    recarregáveis é por sua conta e risco.**

    Se mesmo assim você usar um suporte de baterias 18650 de 2 células (ele cabe na base de 120 mm):

    - Use somente células **protegidas** (proteção contra curto-circuito, sobrecorrente, sobrecarga e descarga excessiva), ligadas **em série**.
    - Carregue as células fora do suporte, no seu próprio carregador.
    - Escolha células especificadas para cerca de 3 A contínuos e 5 A de pico.
    - Monte os pilares traseiros nos **furos livres externos** da base.
    - Monte o batente do suporte de baterias atrás da bateria, nos dois furos livres, com dois parafusos M3 escareados.
    - Use o **aro do LiDAR mais largo**, que corresponde às novas posições dos pilares traseiros.

![A adaptação com suporte de baterias 18650.](https://makerspet.com/wp-content/uploads/2026/04/Mini_with_BDC_30P_18650_battery_holder.webp)

## Conecte o LiDAR

1. Ligue os fios do cabo adaptador do LiDAR ao conector `LIDAR` da placa:

    | Pino do conector | GND | TX | PWM | +5V |
    |---|---|---|---|---|
    | Cor do fio | preto | amarelo | vermelho | verde |

    Cabos de novos lotes podem usar outras cores; siga as marcações dos pinos.

![Ligue os fios do LiDAR à placa.](frames/connect_lidar_wires.jpg)

2. Alinhe o plugue com o conector do LiDAR e empurre-o com cuidado até ouvir um clique.
3. Dobre os fios com capricho e coloque o LiDAR no robô.

<div class="pair" markdown="1">
![Alinhe o plugue e empurre com cuidado até ouvir o clique.](frames/align_plug_with_lidar_connector_and_push_plug_in_gently_until_click.jpg)
![Dobre os fios e coloque o LiDAR.](frames/fold_wires_and_place_lidar.jpg)
</div>

Não fixe o LiDAR antes de carregar o firmware.


## Conecte ao seu computador

Coloque o LiDAR com cuidado ao lado, na mesa, ainda ligado à placa, para alcançar o conector USB do
ESP32-E. Conecte o ESP32 ao seu computador com um cabo USB. O robô está pronto para receber o
firmware.

![Pronto para carregar o firmware!](yt:6GtjAB19GP8@4:32)

!!! tip
    Se o computador não reconhecer o ESP32, tente outro cabo USB. Alguns só transmitem energia.

## Dicas de solução de problemas {: #troubleshooting-tips }

**Uma conexão no borne com parafuso falha.** Normalmente a ponta desencapada está curta demais.
Desencape ainda mais do que no vídeo.

![Desencape os fios ainda mais do que o mostrado.](frames/even_longer_than_shown.jpg)

**Um parafuso não firma no plástico.** O aperto excessivo espanou a rosca. Enfie uma pequena lasca de
madeira no furo e aparafuse de novo.

![Insira uma lasca de madeira para recuperar a rosca.](frames/insert_a_splinter_to_fix_thread.jpg)

**A carcaça do conector do motor deslizou para cima.** A carcaça de plástico pode deslizar para cima
e sair dos pinos do conector. Pressione-a de volta até o fim antes de encaixar o cabo.

![A carcaça do conector deslizou totalmente para cima; pressione-a de volta.](frames/slide_connector_housing_up_fully.jpg)

**Um motor funciona e o outro não.** Troque as conexões dos dois motores entre si. Se o problema mudar
de lado, a culpa é do motor (ou do cabo); se continuar do mesmo lado, verifique os bornes desse lado.

![Troque as conexões dos dois motores.](frames/swap_two_motors_connections.jpg)

**Verifique as luzes verdes dos encoders.** Com as pilhas ligadas, a placa do encoder de cada motor
deve mostrar uma luz verde. Se uma estiver apagada, aquele encoder está sem alimentação: verifique as
pilhas, a chave e as conexões motor-cabo e cabo-placa.

![Verifique as luzes dos encoders dos motores.](frames/check_motor_encoder_lights.jpg)

!!! update "Desde a gravação do vídeo: mais verificações dos motores, do guia"
    - Nenhuma **aba de pilar da placa encosta em um motor** (veja *Motores*).
    - A **chave liga/desliga está em ON**, as pilhas estão conectadas e não estão fracas. O LED de alimentação do ESP32 deve acender.
    - Os fios dos motores estão nos **bornes corretos**, nenhum partido ou frouxo.
    - **Nenhuma sujeira na caixa de redução**; ela pode travar as engrenagens e queimar o motor.
    - **Parafusos do motor sem aperto excessivo**; plástico entortado pode prender as engrenagens ou o disco do encoder.
    - Gire o ímã com cuidado para girar o eixo interno do motor. Ele deve girar livremente; se não girar, o motor ou a caixa de redução podem estar travados.
    - Os sensores do encoder podem entortar e encostar na roda do encoder. Desentorte-os com cuidado e verifique se o ímã do encoder gira livremente.
    - Nenhum cabo raspa no ímã do encoder de um motor.

    As verificações que precisam do firmware e do ROS2 rodando, como um motor que só gira na
    velocidade máxima ou em um só sentido, estão no capítulo de inicialização.

!!! update "Desde a gravação do vídeo: pilhas conectadas, mas sem energia"
    - Verifique a chave ON/OFF da placa.
    - Verifique se os fios das pilhas estão nos bornes certos e com bom contato; meça a tensão no borne de alimentação da placa.
    - Verifique a **polaridade**. A polaridade invertida queima a placa.
    - Verifique se as pilhas fazem bom contato no suporte (mexa nas que estiverem apertadas) e meça cada uma.

Em seguida, instale o software e carregue o firmware.

![O robô pronto. Boa montagem!](frames/the_finished_robot.jpg)
