# 4. Mapeie seu espaço dirigindo o robô

Vídeo (em inglês): [Map your room Step by Step using Arduino/ROS2 self-driving robot](https://youtu.be/7uo4BGxWHCA)
{: .video-link }

Neste capítulo, você dirige o robô pela casa usando o teclado do PC enquanto o ROS2 constrói um mapa
a partir das varreduras do LiDAR e, no fim, salva o mapa no PC. No próximo capítulo, o robô usa
esse mapa para andar sozinho.

Você precisa do robô montado, gravado e conectado (capítulos 1–3), além do Docker Desktop, do VcXsrv
e do PowerShell no seu PC com Windows. Mapear um ou dois cômodos leva cerca de 15–30 minutos.

![O robô mapeia os cômodos com seu LiDAR e depois anda sozinho usando esse mapa.](yt:7uo4BGxWHCA@0:05)

## Prepare seu espaço

Um LiDAR enxerga uma única fatia horizontal fina, na altura do laser, então algumas coisas são
invisíveis para ele.

!!! update "Desde a gravação do vídeo"
    - Bloqueie, por exemplo com papelão, os objetos que o LiDAR não consegue detectar: pretos
      (não reflexivos), transparentes, baixos demais para alcançar o plano do laser, muito finos ou
      vazados (tela fina), muito iluminados por luz infravermelha próxima (luz do sol, lâmpadas
      incandescentes), e espelhos ou objetos muito reflexivos.
    - O robô não passa por tapetes grossos nem por soleiras com mais de uns 5 mm (1/5″).
    - Mantenha o ambiente parado durante o mapeamento; por exemplo, não abra nem feche portas.
    - Arrume a bagunça e deixe bastante espaço entre os obstáculos.
    - Bloqueie rampas inclinadas. Uma rampa inclina o plano do laser e estraga o mapa.

## Inicie o software de robótica

1. Verifique se o Docker Desktop está rodando.

2. Inicie o servidor X, de que o RViz precisa para abrir sua janela: execute o XLaunch, mantenha
   **Multiple windows**, defina **Display number** como `0`, clique em **Next** nas telas
   seguintes e em **Finish**. O ícone dele aparece na bandeja do sistema.

    ![No XLaunch, defina o Display number como zero.](yt:7uo4BGxWHCA@0:50#crop=0.05,0,0.9,0.62)

3. Abra o Windows PowerShell.
4. Clique na janela do PowerShell e pressione **Alt+Shift+-** para dividi-la na horizontal. Repita
   até ter três painéis: superior, do meio e inferior.

5. Na janela **superior**, inicie o software de robótica:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Em relação ao capítulo 3, isto acrescenta `-v c:\maps:/root/maps`, que compartilha `C:\maps`
    do Windows com `/root/maps` (`~/maps`) no contêiner. Sem isso, o `--rm` apagaria seu mapa
    quando o contêiner fosse encerrado.

    ![Inicie a imagem Docker com a pasta de mapas compartilhada.](yt:7uo4BGxWHCA@1:23)

6. Nas janelas **do meio** e **inferior**, abra shells no mesmo contêiner:

    ```
    docker exec -it makerspet bash
    ```

    Cada uma mostra um prompt `root@...:/ros_ws#`.

    ![Abra mais dois shells com docker exec.](yt:7uo4BGxWHCA@1:30)

7. Clique em `https://github.com/kaiaai/kaiaai` na mensagem de inicialização e role até
   **Command cheat sheets** › **Operate a physical robot** para copiar e colar os comandos.

    ![A folha de referência para um robô físico.](yt:7uo4BGxWHCA@1:44#crop=0,0,0.42,1)

## Inicialize o robô

1. Na janela **superior**, inicie o ROS2 e o agente micro-ROS ao qual o robô se conecta:

    ```
    ros2 launch kaiaai_bringup physical.launch.py
    ```

    ![Inicie o ROS2 e o micro-ROS na janela superior.](yt:7uo4BGxWHCA@1:52)

2. Ligue o robô e coloque-o no chão.

    <div class="pair" markdown="1">
    ![Ligue a chave liga/desliga.](yt:7uo4BGxWHCA@1:58)
    ![Coloque o robô no chão.](yt:7uo4BGxWHCA@2:02)
    </div>

3. Quando o robô se conecta, a janela superior mostra as mensagens dele, incluindo o modelo do
   LiDAR.

    ![O robô se conectou.](yt:7uo4BGxWHCA@2:07#crop=0.59,0,0.41,0.28)

!!! note
    Linhas ocasionais de `message(s) lost` e `RESULT_CRC_ERROR` são normais via WiFi. Para que
    sejam raras, dê ao robô um sinal de WiFi forte e mantenha a rede tranquila enquanto ele roda:
    por exemplo, não assista a vídeos em outro PC ou celular na mesma rede WiFi.

## Inicie a teleoperação e o mapeamento

1. Na janela **inferior**, inicie a teleoperação pelo teclado:

    ```
    ros2 run kaiaai_teleop teleop_keyboard
    ```

    ![Inicie a teleoperação na janela inferior.](yt:7uo4BGxWHCA@2:15)

2. Na janela **do meio**, inicie o Nav2 com SLAM (localização e mapeamento simultâneos) e o
   RViz:

    ```
    ros2 launch kaiaai_bringup navigation.launch.py slam:=True
    ```

    ![Inicie o mapeamento na janela do meio.](yt:7uo4BGxWHCA@2:27)

3. O RViz abre depois de alguns segundos e mostra o mapa começando a se formar.

    ![O mapa começa a se formar em volta do robô.](yt:7uo4BGxWHCA@2:38)

!!! note
    A referência de comandos também lista `ros2 launch kaiaai_bringup cartographer.launch.py` em
    "Create a map while driving manually". O vídeo usa `navigation.launch.py slam:=True`.

## Dirija pelo espaço e faça o mapa

1. Clique na janela **inferior** para que ela receba as teclas que você pressiona.
2. Dirija o robô:

    | Tecla | Ação |
    |---|---|
    | `w` / `x` | aumenta / diminui a velocidade linear (para a frente) |
    | `a` / `d` | aumenta / diminui a velocidade angular (de giro) |
    | `s` | segue reto |
    | `CAPS` | passo grande |
    | `Space` | parada forçada |
    | `CTRL-C` | sair |

    As teclas mudam a velocidade em passos; o robô continua andando até você mudá-la ou pressionar
    `Space`.

    ![As teclas de teleoperação.](yt:7uo4BGxWHCA@2:30#crop=0.59,0.52,0.41,0.38)

3. Dirija o mais devagar possível. O vídeo usa 0.05 m/s e 0.2 rad/s, um ou dois toques de tecla a
   partir do robô parado.

    ![Dirija devagar para ter um mapa melhor.](yt:7uo4BGxWHCA@2:53)

4. Passe por todos os cômodos, seguindo as paredes e contornando os móveis, até o mapa não ter
   falhas.

    ![O mapa cresce enquanto o robô explora (velocidade 16×).](yt:7uo4BGxWHCA@3:10)

!!! update "Desde a gravação do vídeo"
    **Mapa torto ou distorcido?** Ande e gire devagar; movimentos rápidos distorcem muito o SLAM.
    Verifique os sensores com `ros2 launch kaiaai_bringup monitor_robot.launch.py` e comece com um
    cômodo simples (um obstáculo central).

    **O mapa distorce ou o robô sai dele?** Provavelmente a velocidade das rodas não corresponde ao
    comando, em geral por causa de um PPR (pulsos por volta) errado do encoder no `config.yaml`.
    Leia o valor com `ros2 param get /pet motor.encoder.ppr`. Para medi-lo, conte os pulsos do
    encoder em uma volta da roda e divida por 4 (o firmware multiplica o PPR por 4 por causa das
    bordas em quadratura). Defina o PPR correto e um Max RPM alcançável e carregue de novo os dados
    do sketch.

    **A varredura escorrega para o lado quando o robô anda reto?** Se a rotação parece correta e a
    odometria está calibrada, o LiDAR está montado girado em relação ao seu frame no URDF.
    Acrescente o desvio de yaw ao rpy da junta do laser; para um LiDAR montado virado 180°,
    acrescente 3.14 rad.

## Salve o mapa e desligue

1. Clique na janela **inferior** e pressione **Ctrl+C** para parar a teleoperação.

2. Na mesma janela, salve o mapa:

    ```
    ros2 run nav2_map_server map_saver_cli -f ~/maps/map --ros-args -p save_map_timeout:=60.0
    ```

    Isso grava `map.pgm` (a imagem) e `map.yaml` (resolução e origem) em `C:\maps`. Espere pela
    mensagem `Map saved successfully`.

    ![Salve o mapa.](yt:7uo4BGxWHCA@4:23.5)

    ![Mapa salvo com sucesso.](yt:7uo4BGxWHCA@4:25#crop=0.59,0.52,0.41,0.48)

3. Pressione **Ctrl+C** nas janelas do meio e superior e espere os processos terminarem.

    ![Encerre todas as tarefas com Ctrl+C.](yt:7uo4BGxWHCA@4:30)

4. Digite `exit` em cada shell e feche o PowerShell.
5. Desligue o robô.

!!! update "Desde a gravação do vídeo"
    O `--rm` descarta as alterações feitas dentro do contêiner (seu mapa está seguro em `C:\maps`).
    Para manter outras alterações, como arquivos de configuração editados, faça commit do contêiner
    em execução a partir de outra janela do PowerShell *antes* de sair dele:

    ```
    docker container commit makerspet kaiaai/kaiaai:iron
    ```

    Não faça commit nem publique uma imagem que contenha segredos, como as credenciais do seu WiFi.

## Veja seu mapa

1. Abra o Explorador de Arquivos e digite `C:\maps` na barra de endereço.

    ![Vá para C:\maps no Explorador de Arquivos.](yt:7uo4BGxWHCA@4:58#crop=0,0.33,1,0.67)

    ![map.pgm e map.yaml.](yt:7uo4BGxWHCA@5:03#crop=0,0.33,1,0.45)

2. Abra o `map.pgm` em um visualizador que leia PGM: o GIMP para Windows
   (https://www.gimp.org/downloads/), como no vídeo, ou o XnView, mais leve. Branco é espaço livre,
   preto são obstáculos, cinza é área não explorada.

    ![O mapa no GIMP.](yt:7uo4BGxWHCA@5:12)

3. Se o mapa aparecer girado, use **View › Flip & Rotate › Rotate 90° counter-clockwise** (ou a
   opção que servir) no GIMP.
   Isso gira a visualização, não o arquivo.

    ![Gire a visualização no GIMP.](yt:7uo4BGxWHCA@5:18)

!!! tip
    Não edite nem salve de novo o `map.pgm`. O robô o usa, junto com o `map.yaml`, no próximo
    capítulo.

Um mapa limpo tem paredes retas, contornos fechados e poucos pontos soltos. Se o seu estiver muito
mais bagunçado, arrume o espaço, dirija mais devagar e mapeie de novo.

![Um mapa limpo.](https://makerspet.com/wp-content/uploads/2026/04/clean_map.webp)

A seguir: deixe o robô andar sozinho usando este mapa.
