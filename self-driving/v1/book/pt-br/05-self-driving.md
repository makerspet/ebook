# 5. Deixe o robô explorar e andar sozinho

Vídeo (em inglês): [Arduino/ROS2 robot self-drives - operation instructions](https://youtu.be/81-9q7QfkHs)
{: .video-link }

Agora seu robô anda sozinho. Primeiro ele explora seu espaço e constrói um mapa. Depois você salva
o mapa e clica em qualquer ponto no RViz; o robô planeja um caminho, vai até lá e desvia dos
obstáculos.

Seu robô deve estar montado, inicializado e conectado ao WiFi e ao PC. O capítulo 4 ajuda: ele usa a
mesma imagem Docker, os mesmos terminais e o RViz. Reserve cerca de 30 minutos, a maior parte
assistindo ao robô explorar.

![O robô anda sozinho por baixo de uma cadeira; o RViz mostra o mapa e o caminho planejado.](yt:RCPUQmvS37Q@0:14)

## Prepare seu espaço

O LiDAR só enxerga obstáculos em um plano horizontal, na altura do sensor; tudo o que fica mais
baixo é invisível. O robô também fica preso em tapetes grossos e soleiras altas.

1. Retire os objetos baixos ou bloqueie-os com papelão para que o LiDAR possa vê-los.
2. Retire ou bloqueie tapetes grossos e soleiras altas.

![Bloqueie os obstáculos baixos com papelão ou retire-os.](yt:81-9q7QfkHs@0:44)

![Retire os tapetes grossos.](yt:81-9q7QfkHs@0:46)

!!! update "Desde a gravação do vídeo"
    Prepare também o seguinte:

    - Bloqueie (por exemplo, com papelão) os objetos que o LiDAR não consegue detectar: pretos (não
      reflexivos), transparentes, baixos demais para o plano do laser, pequenos demais (como uma
      tela fina e vazada), espelhos e objetos muito reflexivos, e objetos sob luz infravermelha
      próxima intensa (luz do sol, lâmpadas incandescentes).
    - O robô não passa por tapetes grossos nem por soleiras com mais de uns 5 mm (1/5″).
    - Mantenha o ambiente parado durante o mapeamento; por exemplo, não abra nem feche portas.
    - Arrume a bagunça e deixe bastante espaço entre os obstáculos.
    - Bloqueie rampas inclinadas: elas inclinam o plano do laser do LiDAR e bagunçam o mapa.

## Inicie o software de robótica

Você vai usar três janelas de comando: uma para o contêiner Docker e a conexão com o robô, uma para
o mapeamento e a navegação, e uma para a exploração e para salvar o mapa.

1. Abra o Windows PowerShell, clique na janela e pressione **Alt+Shift+-** para dividi-la na
   horizontal. Repita até ter três painéis: superior, do meio e inferior.

2. Na janela superior, inicie a imagem Docker:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   `-v c:\maps:/root/maps` compartilha `c:\maps` do seu PC com o contêiner, para que o mapa salvo
   continue existindo quando o contêiner parar.

![Inicie a imagem Docker na janela superior.](yt:81-9q7QfkHs@1:16)

!!! tip
    Inicie primeiro o servidor X: abra o **XLaunch** pela área de trabalho com o display number `0`
    (capítulo 2). Sem ele, o RViz não consegue abrir sua janela.

!!! update "Desde a gravação do vídeo"
    Também existe uma imagem do ROS 2 Jazzy, `kaiaai/kaiaai:jazzy`, ao lado da `kaiaai/kaiaai:iron`.
    Para usá-la, troque a tag no fim do comando.

3. Clique com Ctrl no link de ajuda `https://github.com/kaiaai/kaiaai` que o contêiner mostra.
   Todos os comandos deste capítulo estão lá, em **Command cheat sheets**, prontos para copiar e
   colar.

![Clique com Ctrl no link de ajuda para abrir a referência de comandos.](yt:81-9q7QfkHs@1:24)

4. Em cada uma das outras duas janelas, abra um shell Bash dentro do contêiner:

    ```
    docker exec -it makerspet bash
    ```

![Abra um shell Bash nas janelas do meio e inferior.](yt:81-9q7QfkHs@1:30)

## Conecte-se ao seu robô

1. Na janela superior, inicie a comunicação com o robô:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

![Inicie a comunicação com o robô na janela superior.](yt:81-9q7QfkHs@1:48)

2. Ligue o robô e coloque-o no chão. Quando ele se conecta ao WiFi e ao PC, a janela superior
   mostra as mensagens dele.

![O robô está conectado: a janela superior mostra as mensagens dele.](yt:81-9q7QfkHs@2:02)

## Deixe o robô explorar e criar um mapa

1. Na janela do meio, inicie o mapeamento, a navegação e a visualização. `slam:=True` constrói um
   mapa novo enquanto navega (SLAM: localização e mapeamento simultâneos):

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

![Inicie o mapeamento e a navegação na janela do meio.](yt:81-9q7QfkHs@2:14)

2. O RViz abre com o início do mapa e o painel **Navigation 2** à esquerda.

![O RViz com o início do mapa e o painel Navigation 2.](yt:81-9q7QfkHs@2:24#crop=0.18,0,0.82,1)

3. Na janela inferior, inicie a exploração:

    ```
    ros2 launch explore_lite explore.launch.py
    ```

![Inicie a exploração na janela inferior.](yt:81-9q7QfkHs@2:34)

4. Assista ao robô explorar. O software continua mandando o robô para as *fronteiras*, as bordas
   entre as áreas mapeadas e as desconhecidas, até não sobrar nada para explorar.

![O mapa cresce enquanto o robô explora.](yt:81-9q7QfkHs@2:52)

5. Quando não sobram fronteiras, o robô volta ao ponto de partida e a janela inferior informa
   `All frontiers traversed/tried out, stopping.`

![Exploração concluída: o mapa está completo.](yt:81-9q7QfkHs@2:56)

## Salve o mapa

1. Pressione Ctrl-C na janela inferior para parar a exploração.

2. Na mesma janela, salve o mapa:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

3. Procure a mensagem `Map saved successfully`. O mapa são dois arquivos, `/root/maps/map.pgm` (a
   imagem) e `/root/maps/map.yaml` (as configurações dele), que também ficam em `c:\maps` no seu PC.

![O map_saver_cli informa que o mapa foi salvo.](yt:81-9q7QfkHs@3:24#crop=0.615,0.52,0.385,0.48)

## Envie o robô a um destino

A navegação continua rodando com seu mapa novo, então você já pode mandar o robô para vários
lugares.

1. Clique em **Nav2 Goal** na barra de ferramentas do RViz.

![Clique em Nav2 Goal.](yt:81-9q7QfkHs@3:24)

2. Clique e segure no ponto do mapa aonde você quer que o robô vá.
3. Arraste para definir a direção para a qual ele deve ficar virado ao chegar (a seta verde).
4. Solte e veja seu robô andar sozinho.

<div class="pair" markdown="1">
![Clique e segure no destino.](yt:81-9q7QfkHs@3:26)
![Arraste para definir a orientação e solte.](yt:81-9q7QfkHs@3:28)
</div>

![O robô segue o caminho planejado (a linha fina) até o objetivo.](yt:81-9q7QfkHs@3:30)

5. Experimente mais alguns destinos.

## Ande sozinho usando o mapa salvo

Da próxima vez, pule a exploração e carregue o mapa salvo.

1. Pressione Ctrl-C na janela do meio para parar o mapeamento e a navegação.

2. Na janela do meio, inicie a navegação com o mapa salvo:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py map:=$HOME/maps/map.yaml
    ```

![Inicie a navegação com o mapa salvo.](yt:81-9q7QfkHs@4:06)

3. O RViz mostra o mapa salvo. O robô ainda não sabe onde está, então o painel **Navigation 2**
   mostra `unknown`.

4. Clique em **2D Pose Estimate** na barra de ferramentas.

![Clique em 2D Pose Estimate.](yt:81-9q7QfkHs@4:20)

5. Clique e segure na posição *atual* do robô no mapa, arraste na direção para a qual ele está
   virado e solte.

![Clique na posição do robô e arraste para corresponder à orientação dele.](yt:81-9q7QfkHs@4:28)

6. Aparece uma nuvem de setas verdes: os palpites do robô sobre sua posição. Ela se estreita à
   medida que o robô anda e compara as leituras do LiDAR com o mapa. O robô está pronto.

![A nuvem verde de partículas mostra a posição estimada.](yt:81-9q7QfkHs@4:32)

7. Defina um destino com **Nav2 Goal**, como antes.

8. O painel **Navigation 2** mostra se a navegação e a localização estão `active`, o tempo estimado
   de chegada, a distância restante, o tempo decorrido e o número de recuperações.

![O painel Navigation 2 mostra o estado da navegação.](yt:81-9q7QfkHs@4:50#crop=0,0.08,0.3,0.5)

<div class="page-break"></div>

## Desligue tudo

1. Pressione Ctrl-C em cada janela.

2. Digite `exit` na janela superior para parar o contêiner Docker. Ele foi iniciado com `--rm`,
   então é removido; seu mapa está seguro em `c:\maps`.

3. Feche o PowerShell.

## Se a navegação falhar: erros "Goal Failed"

**Goal Failed** significa que o robô não encontrou um caminho seguro até o objetivo. Em geral, os
obstáculos estão próximos demais uns dos outros. O robô quer bastante espaço em volta: se o caminho
passa perto demais de um obstáculo, mesmo sem encostar nele, o robô se recusa a andar.

Para resolver:

- Faça um mapa limpo. Se ele estiver torto ou bagunçado, mapeie de novo, dirigindo devagar.
- Retire obstáculos.
- Deixe bastante espaço entre os que sobrarem.

![Um mapa bonito e limpo.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

!!! warning
    A navegação também falha se o seu PC for lento demais. Fique de olho em erros como
    `Transform data too old when converting from odom to map`: o processamento da odometria demorou
    demais. Feche outros programas pesados ou use um PC mais rápido.

## Ajuste da navegação

Para ajustar o mapeamento e a navegação, edite o `navigation.yaml`. Dentro do contêiner, ele fica
aqui:

```
/ros_ws/src/makerspet_mini/config/navigation.yaml
```

O ajuste exige experimentação; procure "ROS2 Nav2 tuning" para encontrar tutoriais. As
configurações que você provavelmente vai mudar:

- **Velocidade.** Quem define a velocidade autônoma é o controlador do Nav2, não a teleoperação.
  Em `controller_server`, dentro de `FollowPath`:
  - `max_vel_x`: velocidade máxima para a frente em m/s (padrão 0.22). Aumente aos poucos, por
    exemplo para 0.30, e defina `max_speed_xy` com o mesmo valor.
  - `max_vel_theta`: velocidade máxima de giro em rad/s (padrão 1.0).
  - `acc_lim_x` e `acc_lim_theta`: opcionalmente, para chegar mais rápido à velocidade desejada.
- **Raio de inflação (inflation radius).** A distância que o robô mantém dos obstáculos. Um valor
  maior é mais seguro, mas causa mais erros "Goal Failed" em espaços apertados.

!!! warning
    Mantenha `max_vel_x` bem abaixo de 0.4 m/s, o limite mecânico do sistema de tração (motor de
    200 RPM, com redução para 90%). Uma velocidade maior também dá ao planejador menos tempo para
    reagir, então aumente os valores em passos pequenos e teste cada mudança.

Reinicie o launch de navegação (Ctrl-C e inicie de novo) para aplicar as mudanças. O contêiner com
`--rm` perde suas edições quando para; para mantê-las, faça commit dele na sua imagem a partir de
uma janela de comando do Windows antes de sair:

```
docker container commit makerspet kaiaai/kaiaai:iron
# or, if you run the Jazzy image:
docker container commit makerspet kaiaai/kaiaai:jazzy
```

!!! tip
    Encontrou valores melhores que os padrões do `navigation.yaml`? Por favor, compartilhe no fórum
    de suporte da Maker's Pet.

!!! note "Usar mais de um robô"
    Inicie um contêiner Docker por robô, cada um com um `--name` e uma porta UDP do host únicos, e
    aponte a configuração de WiFi de cada robô para a porta dele. Por exemplo (com as demais opções
    como acima):

    ```
    docker run --name makerspet1 ... -p 8888:8888/udp ... kaiaai/kaiaai:iron
    docker run --name makerspet2 ... -p 8889:8888/udp ... kaiaai/kaiaai:iron
    ```

    Depois abra um shell com `docker exec -it makerspet1 bash` ou `docker exec -it makerspet2 bash`.
