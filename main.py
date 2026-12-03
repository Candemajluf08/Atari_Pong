import Variables
import dibujo
import mov_pal
import mov_pel
import puntuacion
import os
import time

# Bucle principal
while Variables.puntaje_P1 < 10 and Variables.puntaje_P2 < 10:

    # Limpiar la terminal
    os.system("cls")

    # Dibujar la cancha
    dibujo.Dibujar()

    # Mover las paletas
    if not mov_pal.mover_paletas():
        break

    # Mover la pelota
    mov_pel.mover_pelota()

    # Actualizar la puntuacion
    puntuacion.puntuacion()

    # Controlar la velocidad del juego
    time.sleep(0.05)


# Mostrar resultado final
os.system("cls")
dibujo.Dibujar()

if Variables.puntaje_P1 >= 10:
    print("¡Felicidades JUGADOR 1! Has ganado la partida. 🥳")

elif Variables.puntaje_P2 >= 10:
    print("¡Felicidades JUGADOR 2! Has ganado la partida. 🥳")

else:
    print("Partida finalizada.")
