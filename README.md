## PROYECTO INTEGRADOR DE LA ASIGNATURA - Desarrollo de un videojuego inspirado en Atari Pong

<ins>Alumna:</ins> Candela Martina Fernandez Majluf
<br><ins>Institución:</ins> Universidad Internacional del Ecuador
<br><ins>Facultad:</ins> Ingenierías digitales y Tecnologías emergentes
<br><ins>Carrera:</ins> Ingeniería en Software
<br><ins>Asignatura:</ins> Lógica de Programación
<br><ins>Docente:</ins> Lilian Ramos
<br><ins>Fecha:</ins> 13 de diciembre de 2026

Enlace a los videos de explicación del trabajo autónomo 2: https://drive.google.com/drive/folders/1o-qr3VswjvsUX_qAZHpT2agiShazs1RY?usp=sharing

**OBJETIVO DEL SISTEMA:**
<br>El objetivo de este proyecto es desarrollar una versión del clásico videojuego Pong que funcione exclusivamente en la terminal de Python, sin utilizar interfaces gráficas ni librerías externas. El juego consiste en una partida entre dos jugadores (PvP), en la que cada uno controla una paleta y debe evitar que la pelota sobrepase su extremo de la cancha. El primer jugador en conseguir 10 puntos gana la partida. Mediante este proyecto se busca aplicar los conocimientos adquiridos en la asignatura de Fundamentos de la Programación, como el uso de variables, operadores lógicos, estructuras condicionales, bucles, funciones y estructuras de datos.

**DESCRIPCIÓN DE FUNCIONALIDADES:**
<br>* **Representación de la cancha:** dibujo del escenario mediante caracteres de texto en la terminal.
<br>* **Modalidad multijugador:** permite que dos jugadores participen desde un mismo teclado.
<br>* **Movimiento de las paletas:** permite desplazarlas verticalmente, respetando los límites de la cancha, mediante las telcas "W" y "S" para el lado izquierdo y las flechas de arriba y abajo para el lado derecho.
<br>* **Movimiento de la pelota:** desplazamiento automático a partir de sus coordenadas y velocidades.
<br>* **Detección de colisiones:** permite que la pelota rebote al entrar en contacto con las paletas o los límites superior e inferior de la cancha.
<br>* **Sistema de puntuación:** asigna un punto al jugador contrario cuando la pelota sobrepasa uno de los extremos de la cancha.
<br>* **Reinicio de la pelota:** devuelve la pelota a su posición central después de cada punto.
<br>* **Detección del ganador:** finaliza la partida cuando uno de los jugadores alcanza los 10 puntos y aparece un mensaje felicitando al ganador.
<br>* **Actualización de la pantalla:** permite visualizar el movimiento de los elementos del juego en tiempo real.
<br>* **Salir de la partida:** permite abandonar la partida a voluntad de los jugadores presionando la tecla "Escape".

**HERRAMIENTAS UTILIZADAS:**
<br>- **Python (versión 3.13):** lenguaje de programación utilizado para desarrollar el videojuego.
<br>- **Visual Studio Code:** editor de código utilizado durante el desarrollo.
<br>- **RAPTOR:** herramienta utilizada para diseñar los diagramas de flujo y establecer la lógica del algoritmo antes de su implementación.
<br>- **GitHub:** plataforma utilizada para almacenar el código fuente y registrar los avances del proyecto.

**LIMITACIONES:**
<br>Durante el desarrollo del proyecto surgieron algunas limitaciones relacionadas con los conocimientos de programación adquiridos hasta el momento y las herramientas utilizadas. Inicialmente, se había planteado incorporar una interfaz gráfica, un menú principal y opciones para pausar, reanudar y reiniciar la partida. Sin embargo, se decidió reducir el alcance del proyecto y priorizar las funcionalidades esenciales del videojuego. Asimismo, el uso exclusivo de la terminal presentó ciertas dificultades relacionadas con la fluidez de las animaciones y la respuesta de los controles del teclado. A pesar de estas limitaciones, se logró desarrollar una versión funcional de Pong que cumple con su objetivo principal, dejando abiertas diversas posibilidades de mejora para futuras versiones.

