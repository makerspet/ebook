# 7. Programe seu robô

Neste capítulo, você escreve e roda dois programas curtos em Python:

- **Virar para o objeto mais próximo.** O robô gira no lugar na direção de qualquer coisa a menos de
  25 cm. É pequeno o bastante para testar na sua mesa.
- **Me siga.** O robô segue o objeto mais próximo à frente dele, mantendo 40 cm de distância. Ande
  devagar e ele segue seus pés.

Você testa cada programa primeiro na simulação (capítulo 6) e depois no robô real. Não é preciso
teoria de robótica: você copia o código, roda e observa o robô. Cada programa vem seguido de uma
explicação curta.

## Como um programa conversa com o robô

O software do robô é construído sobre o ROS 2, em que os programas trocam mensagens em *tópicos*
com nome. Seus programas usam só dois:

- `/scan`: as leituras de distância do LiDAR, um círculo completo cerca de cinco vezes por segundo.
- `/cmd_vel`: comandos de movimento, uma velocidade para a frente e uma velocidade de giro. O app de
  teleoperação pelo teclado do capítulo 3 também envia seus comandos para cá.

Cada programa lê `/scan`, decide como se mover e envia um comando para `/cmd_vel`. O mesmo programa
funciona na simulação e no robô real.

## Prepare uma pasta para o seu código

O software do robô roda em um contêiner Docker, e tudo o que você salva dentro dele se perde quando o
contêiner é encerrado. Em vez disso, guarde seus programas no PC e compartilhe a pasta com o
contêiner.

1. Crie a pasta `C:\robot_code`.
2. Inicie o contêiner para a simulação como no capítulo 6, com mais uma opção `-v` para a pasta do
   código:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Dentro do contêiner, `C:\robot_code` aparece como `/root/code`.

<div class="page-break"></div>

3. Baixe os dois programas para ela:

    ```
    cd /root/code
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/pt-br/face_closest.py
    curl -O https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/pt-br/follow_me.py
    ```

    Você também pode digitá-los a partir deste capítulo: salve cada um em `C:\robot_code` com
    qualquer editor de texto, por exemplo o Bloco de Notas, escolhendo **All files** como tipo de
    arquivo.

!!! note "PC com Ubuntu"
    Use o comando `docker run` para Ubuntu do capítulo 8 com `-v ~/robot_code:/root/code`
    acrescentado e guarde seus programas em `~/robot_code`.

## Programa 1: virar para o objeto mais próximo

### Teste na simulação

1. No primeiro terminal do contêiner, inicie o mundo simulado:

    ```
    ros2 launch kaiaai_gazebo world.launch.py
    ```

2. Em um segundo terminal do contêiner, coloque a bola vermelha 30 cm à direita do robô:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -2.0 -y -0.8
    ```

    O robô começa em `x = -2.0`, `y = -0.5`, virado ao longo de `x`. Sempre coloque os objetos de
    modo que não se sobreponham ao robô; uma bola criada em cima dele o empurra para longe.

3. Rode o programa:

    ```
    cd /root/code
    python3 face_closest.py
    ```

4. Veja o robô girar para a direita até ficar de frente para a bola. O terminal mostra o que o robô
   vê, e `0` significa bem em frente:

    ```
    mais próximo: 0.17 m a   -1 graus
    ```

5. Na janela do Gazebo, pressione **T** (modo de translação), arraste a bola para outro ponto perto
   do robô e veja-o girar de novo. Tudo o que estiver a mais de 25 cm é ignorado.
6. Pressione **Ctrl+C** para parar o programa. Ele para as rodas antes de sair.

### O programa

```python
"""Gira no lugar para ficar de frente para o objeto mais próximo a menos de 25 cm.

Execute dentro do contêiner do software do robô:  python3 face_closest.py
Pare com Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

MAX_DISTANCE = 0.25  # metros: ignora tudo o que estiver mais longe
TURN_SPEED = 1.0     # radianos por segundo, no máximo
ON_TARGET = math.radians(5)  # perto o bastante: para de girar


def robot_angle(scan, i):
    """Ângulo do ponto i da varredura visto pelo robô: 0 = em frente, + = esquerda, - = direita.

    O LiDAR do robô é montado de cabeça para baixo, então seus ângulos correm no sentido contrário
    e começam por trás. 180 graus menos o ângulo da varredura corrige as duas coisas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta à faixa -180..180 graus


class FaceClosest(Node):
    def __init__(self):
        super().__init__('face_closest')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Encontra o ponto válido mais próximo dentro de MAX_DISTANCE.
        closest, angle = MAX_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < closest:
                closest, angle = r, robot_angle(scan, i)
        twist = Twist()
        if angle is not None:
            print(f'mais próximo: {closest:.2f} m a {math.degrees(angle):4.0f} graus')
            if abs(angle) > ON_TARGET:
                # Gira na direção dele: à esquerda com ângulos positivos, à direita com negativos.
                twist.angular.z = max(-TURN_SPEED, min(TURN_SPEED, 2.0 * angle))
        self.cmd.publish(twist)  # um Twist vazio significa "pare"


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # nós mesmos tratamos o Ctrl+C
    node = FaceClosest()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # para as rodas antes de sair
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Como funciona

- `on_scan` roda toda vez que chega uma nova varredura do LiDAR em `/scan`.
- O laço percorre todas as leituras de distância e guarda a mais próxima abaixo de 25 cm.
- `robot_angle` transforma a posição da leitura na varredura em um ângulo em volta do robô: `0` bem
  em frente, positivo para a esquerda, negativo para a direita.
- Se o objeto estiver a mais de 5 graus de distância da frente, o robô gira na direção dele. A
  velocidade de giro cresce com o ângulo, então ele desacelera à medida que se alinha.
  `twist.angular.z` é a velocidade de giro.
- Publicar um `Twist` vazio em `/cmd_vel` para o robô.

### Teste no robô

1. Inicialize o robô como no capítulo 3, iniciando o contêiner com a pasta do código acrescentada:

    ```
    docker run --name makerspet -it --rm -v c:\maps:/root/maps -v c:\robot_code:/root/code -p 8888:8888/udp -p 4430:4430/tcp -e DISPLAY=host.docker.internal:0.0 -e LIBGL_ALWAYS_INDIRECT=0 kaiaai/kaiaai:iron
    ```

    Depois rode `ros2 launch kaiaai_bringup physical.launch.py` e ligue o robô.

2. Coloque o robô na sua mesa, longe de paredes e de outros objetos.
3. Em um segundo terminal do contêiner, rode `python3 /root/code/face_closest.py`.
4. Segure a mão ou um objeto pequeno, como um copo, a cerca de 15–20 cm do robô e mova-o em volta.
   O robô gira para ficar de frente para ele. Com um copo colocado à frente e à esquerda do robô, a
   saída fica assim:

    ```
    mais próximo: 0.14 m a   52 graus
    mais próximo: 0.14 m a   52 graus
    ...
    mais próximo: 0.14 m a   -2 graus
    ```

    O copo começa 52 graus à esquerda; quando o robô fica de frente para ele, o ângulo cai para
    cerca de 0 e o robô para.

    ![O robô girou para ficar de frente para o copo. O notebook mostra a varredura do LiDAR ao vivo no RViz.](frames/robot_faces_cup.jpg)



!!! tip "Qual lado é a frente?"
    Antes de confiar nos movimentos do robô, confira o que ele imprime: segure um objeto na frente
    do robô e a leitura deve ser cerca de `0 graus`; à esquerda dele, cerca de `90`; à direita,
    cerca de `-90`.

## Programa 2: me siga

### Teste na simulação

1. Inicie uma simulação nova (`Ctrl+C` e inicie de novo o `world.launch.py`) para que o robô volte
   ao ponto de partida, virado ao longo de `x`.
2. Coloque a bola 70 cm à frente do robô:

    ```
    ros2 run gazebo_ros spawn_entity.py -entity ball -database red_ball_10in -x -1.3 -y -0.5
    ```

3. Rode o programa:

    ```
    python3 /root/code/follow_me.py
    ```

4. O robô anda em direção à bola e para a cerca de 40 cm dela:

    ```
    seguindo: 0.40 m a    3 graus
    ```

5. No Gazebo, arraste a bola (**T**) um pouco mais para longe ou para o lado. O robô a segue.
   Arraste-a para mais perto e o robô dá ré.
6. Pressione **Ctrl+C** para parar.

### O programa

```python
"""Segue o objeto mais próximo à frente do robô, mantendo 40 cm de distância.

Execute dentro do contêiner do software do robô:  python3 follow_me.py
Pare com Ctrl+C.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

KEEP_DISTANCE = 0.40   # metros: a que distância ficar atrás
SEE_DISTANCE = 1.00    # metros: ignora tudo o que estiver mais longe
SEE_ANGLE = math.radians(30)  # olha 30 graus para cada lado a partir da frente
MAX_SPEED = 0.15       # metros por segundo
MAX_TURN = 1.0         # radianos por segundo


def robot_angle(scan, i):
    """Ângulo do ponto i da varredura visto pelo robô: 0 = em frente, + = esquerda, - = direita.

    O LiDAR do robô é montado de cabeça para baixo, então seus ângulos correm no sentido contrário
    e começam por trás. 180 graus menos o ângulo da varredura corrige as duas coisas.
    """
    a = math.pi - (scan.angle_min + i * scan.angle_increment)
    return math.atan2(math.sin(a), math.cos(a))  # ajusta à faixa -180..180 graus


class FollowMe(Node):
    def __init__(self):
        super().__init__('follow_me')
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Encontra o ponto mais próximo no cone à frente do robô.
        closest, angle = SEE_DISTANCE, None
        for i, r in enumerate(scan.ranges):
            a = robot_angle(scan, i)
            if abs(a) < SEE_ANGLE and scan.range_min < r < closest:
                closest, angle = r, a
        twist = Twist()
        if angle is not None:
            print(f'seguindo: {closest:.2f} m a {math.degrees(angle):4.0f} graus')
            # Anda para reduzir a distância (dá ré se estiver perto demais) e vira na direção do alvo.
            twist.linear.x = max(-MAX_SPEED, min(MAX_SPEED, 0.8 * (closest - KEEP_DISTANCE)))
            twist.angular.z = max(-MAX_TURN, min(MAX_TURN, 2.0 * angle))
        self.cmd.publish(twist)  # nada à vista: pare


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)  # nós mesmos tratamos o Ctrl+C
    node = FollowMe()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.cmd.publish(Twist())  # para as rodas antes de sair
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
```

### Como funciona

- O robô só olha para um cone de 60 graus bem à frente (`SEE_ANGLE`, 30 graus para cada lado) e até
  1 m de distância (`SEE_DISTANCE`). O que estiver mais perto nesse cone é o que ele segue.
- A velocidade para a frente depende da distância: longe demais, anda para a frente; perto demais,
  dá ré; a 40 cm (`KEEP_DISTANCE`), fica parado. `twist.linear.x` é a velocidade para a frente.
- A velocidade de giro vira o robô na direção do objeto, como no programa 1.
- Se não houver nada no cone, o robô para.

### Teste no robô

1. Inicialize o robô como no programa 1 e coloque-o no chão, em um espaço aberto.
2. Fique a cerca de 60 cm à frente dele e rode `python3 /root/code/follow_me.py`.
3. Recue devagar. O robô segue seus pés. Dê um passo na direção dele e ele dá ré.
   Esta é a saída com meu pé na frente do robô, movendo-o em volta:

    ```
    seguindo: 0.66 m a   25 graus
    seguindo: 0.55 m a   -2 graus
    seguindo: 0.57 m a   30 graus
    seguindo: 0.37 m a   -4 graus
    seguindo: 0.29 m a    0 graus
    ```

    ![O robô seguindo meu pé.](frames/robot_follows_foot.jpg)

4. Pressione **Ctrl+C** para parar.

!!! warning
    Mantenha a área livre, comece devagar e deixe uma mão perto do **Ctrl+C**. O robô segue o que
    estiver mais perto à frente dele, que pode ser o pé de uma cadeira em vez de você.

## Deixe do seu jeito

Cada configuração é um valor com nome no início de cada programa. Mude um, salve o arquivo e rode o
programa de novo:

- **Virar para o objeto mais próximo:** defina `MAX_DISTANCE = 0.5` para reagir a objetos a até
  50 cm.
- **Me siga:** defina `KEEP_DISTANCE = 0.6` para ficar mais atrás, ou `SEE_ANGLE = math.radians(15)`
  para uma visão mais estreita, com menos chance de pegar o pé de uma cadeira.
- **Velocidade:** diminua `TURN_SPEED`, `MAX_SPEED` ou `MAX_TURN` para movimentos mais suaves.

Mantenha `MAX_SPEED` bem abaixo da velocidade máxima do robô, de cerca de 0.4 m/s.

## Deixe um assistente de IA dirigir seu robô

Um assistente de programação com IA que pode rodar comandos no seu PC, como o Claude Code, consegue
controlar o robô pelo mesmo contêiner: olhar a varredura do LiDAR, rodar seus programas e enviar
comandos de movimento, tudo a partir de pedidos em linguagem comum. Foi assim que os programas deste
capítulo foram testados em um robô real.

1. Instale um assistente de programação com IA que possa rodar comandos de terminal no seu PC.
2. Inicialize o robô como no capítulo 3, para que o contêiner `makerspet` esteja rodando e o robô
   esteja conectado.
3. Na sua primeira mensagem, passe ao assistente as informações de que ele precisa e suas regras de
   segurança:

    ```
    O software do meu robô roda em um contêiner Docker chamado makerspet, e o robô está conectado.
    Rode comandos nele com: docker exec makerspet bash -lc "<comando>"
    A varredura do LiDAR está em /scan; os comandos de movimento vão para /cmd_vel (geometry_msgs/Twist).
    Os ângulos da varredura são espelhados: o ângulo em volta do robô é 180 graus menos o ângulo da varredura.
    Regras: olhe antes de mover, mantenha a velocidade abaixo de 0.15 m/s, limite cada movimento a 15 segundos
    e sempre termine publicando um Twist zerado em /cmd_vel.
    Primeiro, me diga o que o robô vê a menos de 50 cm.
    ```

4. Depois peça o que quiser, por exemplo:
    - "Coloquei um copo ao lado do robô. Onde ele está?"
    - "Copie o face_closest.py para o contêiner e rode-o por 15 segundos."
    - "Coloquei meu pé na frente do robô. Faça ele seguir meu pé por 10 segundos."

!!! warning
    Assistentes de IA cometem erros. Revise cada comando antes de aprová-lo, mantenha o robô no chão
    e longe de beiradas, e deixe uma mão perto da chave liga/desliga.
