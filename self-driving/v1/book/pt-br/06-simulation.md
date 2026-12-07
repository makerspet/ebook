# 6. Pratique em simulação (sem robô)

Vídeo (em inglês): [Simulate Arduino/ROS2 LiDAR robot using ROS2 Gazebo](https://youtu.be/7RVY4gUWgz4)
{: .video-link }

Artigo complementar (em inglês): [Tutorial: Map, Navigate ROS2 Robot in Simulation](https://makerspet.com/blog/tutorial-map-navigate-ros2-robot-in-simulation/)
{: .video-link }

Você pode fazer este capítulo a qualquer momento depois de instalar o software do PC, mesmo antes de
o kit chegar. Um robô Maker's Pet Mini simulado anda por uma sala de estar simulada no Gazebo, um
simulador 3D de robôs. Ele "enxerga" com um LiDAR simulado e roda o mesmo software de mapeamento
(SLAM) e de navegação (Nav2) do ROS2 que o robô real. Você vai:

1. iniciar o contêiner Docker e a simulação no Gazebo,
2. dirigir o robô pelo teclado,
3. iniciar o SLAM e o Nav2 e ver o mapa se formar no RViz,
4. enviar o robô a objetivos no mapa até a sala estar explorada,
5. salvar o mapa no seu PC.

Leva cerca de 15 minutos depois que o software está instalado. O vídeo foi gravado no Windows; os
comandos para Ubuntu do artigo complementar também estão incluídos.

!!! note "O que você precisa antes"
    - **PC com Windows:** WSL2, Docker Desktop, o servidor X VcXsrv (XLaunch), Windows PowerShell e
      a imagem Docker `kaiaai/kaiaai:iron`, instalados como no capítulo 2.
    - **PC com Ubuntu:** Docker Engine, Terminator e a imagem `kaiaai/kaiaai:iron`, como no
      capítulo 8.
    - Em qualquer caso, pule as etapas do Arduino e do firmware.
    - Opcional: o [XnView](https://www.xnview.com/) (ou qualquer visualizador de `.pgm`) para ver o
      mapa salvo.

## Inicie o Docker, o servidor X e o PowerShell (Windows)

1. Inicie o **Docker Desktop** e espere até ele terminar o "Starting the Docker Engine…".
2. Na aba **Images**, verifique se `kaiaai/kaiaai` com a tag `iron` aparece na lista. Se não
   aparecer, baixe a imagem como no capítulo 2.

![O Docker Desktop rodando com a imagem kaiaai/kaiaai:iron.](yt:7RVY4gUWgz4@0:32)

3. Inicie o **XLaunch**. Mantenha **Multiple windows**, defina **Display number** como `0` (não o
   padrão `-1`) e conclua o assistente como no capítulo 2. As janelas do Gazebo e do RViz aparecem
   nesse servidor X.

![No XLaunch, defina o display number como 0.](yt:7RVY4gUWgz4@0:42#crop=0,0,0.36,0.45)

<div class="page-break"></div>

4. Inicie o **Windows PowerShell**.

!!! tip
    O comando `docker run` abaixo compartilha `C:\maps` com o contêiner como `/root/maps`, então os
    mapas que você salva no Docker vão parar no seu PC.

## Inicie o contêiner Docker

1. No PowerShell, inicie o contêiner (copie o comando do artigo complementar para evitar erros de
   digitação):

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

   O prompt muda para algo como `root@655461ab2cde:/ros_ws#`. `--name makerspet` permite abrir mais
   terminais no mesmo contêiner depois.

![O contêiner está rodando; o prompt começa com root@.](yt:7RVY4gUWgz4@1:36#crop=0.5,0,0.5,0.3)

2. Abra mais dois terminais. Eu divido a janela em painéis (no Windows Terminal, pressione
   **Alt+Shift+-**); abas ou janelas também servem.
3. Em cada um dos novos, entre no contêiner em execução:

    ```
    docker exec -it makerspet bash
    ```

![Um segundo painel aberto no mesmo contêiner com docker exec.](yt:7RVY4gUWgz4@1:58#crop=0.5,0,0.5,0.7)

!!! warning
    Um painel ou aba novo começa no PowerShell puro (`PS C:\Users\...>`), onde os comandos do ROS2
    não funcionam. Rode `docker exec -it makerspet bash` primeiro e verifique se o prompt começa com
    `root@`. Eu cometi esse erro no vídeo.

![Ops: este comando ros2 foi digitado no PowerShell. Rode docker exec primeiro.](yt:7RVY4gUWgz4@3:56#crop=0.5,0.25,0.5,0.25)

### Em um PC com Ubuntu

Use estes comandos do artigo complementar (divida o Terminator em três terminais):

```
sudo docker run --name makerspet -it --rm -v ~/maps:/root/maps -p 8888:8888/udp -e DISPLAY -e QT_X11_NO_MITSHM=1 --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" --volume="${XAUTHORITY}:/root/.Xauthority" kaiaai/kaiaai:iron
```

```
sudo docker exec -it makerspet bash
```

Os mapas são salvos em `~/maps`.

## Inicie a simulação no Gazebo

1. No primeiro terminal do contêiner, inicie o mundo simulado:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Espere a janela do Gazebo; a primeira inicialização demora um pouco. O terminal mostra
   `Successfully spawned entity [makerspet_mini]`.

<div class="pair" markdown="1">
![O Gazebo está iniciando.](yt:7RVY4gUWgz4@2:08)
![A sala de estar simulada; o robô é o pequeno disco vermelho perto da parte de baixo.](yt:7RVY4gUWgz4@2:24)
</div>

!!! note
    Ignore os erros do ALSA / `Could not open playback device`: não há placa de som no Docker.

!!! tip "Como se mover no Gazebo"
    A roda do mouse dá zoom e arrastar move a vista. A bola vermelha grande é só um objeto; o robô é
    o pequeno disco vermelho com o LiDAR preto em cima.

## Dirija o robô manualmente

1. No segundo terminal do contêiner, inicie a teleoperação pelo teclado:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

2. Ela lista suas teclas:

   - `w` / `x`: aumenta / diminui a velocidade linear (para a frente)
   - `a` / `d`: aumenta / diminui a velocidade angular (de giro)
   - `s`: segue reto (para de girar)
   - `Space`: parada forçada
   - `CAPS`: passos grandes
   - `Ctrl-C`: sair

![O teleop_keyboard ao lado do Gazebo; a ajuda das teclas no canto inferior direito.](yt:7RVY4gUWgz4@2:38)

3. Clique no terminal da teleoperação e dirija. Cada toque de tecla muda um pouco a velocidade. O
   robô mantém essa velocidade até você mudá-la; pressione **Space** para parar.

![Dirigindo o robô; cada toque de tecla mostra uma nova velocidade.](yt:7RVY4gUWgz4@3:02)

## Inicie o SLAM e o Nav2

Deixe o Gazebo e a teleoperação rodando.

1. No terceiro terminal do contêiner, execute:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py use_sim_time:=true slam:=True
    ```

   `use_sim_time:=true` usa o relógio do simulador; `slam:=True` constrói um mapa novo em vez de
   carregar um salvo.

![O comando para iniciar a navegação.](yt:7RVY4gUWgz4@4:18#crop=0.5,0.35,0.5,0.15)

2. O RViz abre. Com o SLAM, Localization mostra `inactive`; isso é esperado. No mapa, branco é chão
   livre, contornos escuros são paredes e móveis, cinza-esverdeado é área não explorada.

![O RViz com os painéis Displays e Navigation 2.](yt:7RVY4gUWgz4@4:32)

!!! tip "Como organizar as janelas"
    Eu escondo os painéis laterais do RViz com a setinha na borda esquerda do mapa e coloco o Gazebo
    à esquerda, o RViz à direita e os terminais embaixo. Se o RViz estiver estreito demais, o botão
    **Nav2 Goal** se esconde atrás de um `»` na barra de ferramentas; alargue a janela.

3. Dirija um pouco com a teleoperação e veja o mapa crescer.

![Dirigindo com a teleoperação enquanto o SLAM constrói o mapa.](yt:7RVY4gUWgz4@5:34)

4. Antes de deixar o robô andar sozinho, pare a teleoperação com **Ctrl-C**, senão a teleoperação e
   o Nav2 vão brigar pelos comandos de velocidade.

![Teleoperação parada com Ctrl-C.](yt:7RVY4gUWgz4@5:50#crop=0.5,0.8,0.5,0.2)

## Envie o robô a objetivos

1. Clique em **Nav2 Goal** na barra de ferramentas do RViz.

![O botão Nav2 Goal.](yt:7RVY4gUWgz4@5:56#crop=0.43,0,0.57,0.25)

2. Clique com o botão esquerdo e segure no ponto aonde você quer que o robô vá.
3. Arraste na direção para a qual ele deve ficar virado ao chegar. Uma seta verde mostra o objetivo.
4. Solte.

![Clique, segure e arraste; a seta verde é o objetivo.](yt:7RVY4gUWgz4@6:12#crop=0.43,0,0.57,0.9)

5. O Nav2 planeja um caminho (linha rosa fina) e o robô o segue. Na chegada, o terminal da
   navegação mostra `Reached the goal!` / `Goal succeeded`.

![O Nav2 planeja um caminho e o robô o segue.](yt:7RVY4gUWgz4@6:46)

6. Continue definindo objetivos, de preferência na borda da área explorada (branca), para que o
   LiDAR veja partes novas da sala.

<div class="pair" markdown="1">
![Um objetivo distante, em um canto não explorado.](yt:7RVY4gUWgz4@7:28#crop=0.43,0,0.57,0.9)
![O Nav2 planeja um caminho contornando os móveis.](yt:7RVY4gUWgz4@7:32#crop=0.43,0,0.57,0.9)
</div>

!!! tip "Se o robô ficar preso"
    Se o contador **Recoveries** no painel Navigation 2 subir, mostre o painel lateral, clique em
    **Cancel** e dê um objetivo mais próximo.

![Cancelando um objetivo.](yt:7RVY4gUWgz4@7:58#crop=0.43,0,0.57,0.9)

7. Repita até as paredes formarem um contorno fechado sem nenhum cinza-esverdeado por dentro.

![O mapa pronto.](yt:7RVY4gUWgz4@9:24)

!!! note
    Você também pode mapear a sala inteira manualmente com o `teleop_keyboard`; o SLAM funciona das
    duas formas.

## Salve o mapa

1. Em um terminal livre do contêiner, execute:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

![O comando para salvar o mapa.](yt:7RVY4gUWgz4@9:46#crop=0.5,0.8,0.5,0.2)

2. Espere pela mensagem `Map saved successfully`. `map.pgm` (a imagem do mapa) e `map.yaml`
   (tamanho, resolução, origem) vão para `/root/maps`, que é `C:\maps` no Windows ou `~/maps` no
   Ubuntu.

![Mapa salvo: /root/maps/map.pgm e map.yaml.](yt:7RVY4gUWgz4@9:50#crop=0.5,0.8,0.5,0.2)

3. Abra o `map.pgm` no XnView para vê-lo.

![O mapa salvo no XnView.](frames/living_room_map_viewed_in_xnview.jpg)

## Desligue tudo

1. Feche o RViz. Quando ele perguntar se deve salvar o `navigation.rviz`, clique em **Discard**, a
   menos que você quisesse mudar o layout.

![Fechando o RViz: clique em Discard.](yt:7RVY4gUWgz4@9:58#crop=0.43,0.3,0.4,0.2)

2. Pressione **Ctrl-C** nos terminais da navegação e do Gazebo e espere que eles terminem.
3. Digite `exit` em cada terminal do contêiner. Sair do terminal do `docker run` para o contêiner, e
   o `--rm` o apaga. Seu mapa está seguro em `C:\maps` (ou `~/maps`) no seu PC.

![Saindo do contêiner com exit.](yt:7RVY4gUWgz4@10:06#crop=0.5,0.55,0.5,0.45)
