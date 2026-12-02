import Variables

def puntuacion():

    # Marcador 2
    if Variables.pelotaX < 1:
        Variables.puntaje_P2 += 1

    # Marcador 1
    if Variables.pelotaX > Variables.ancho_cancha:
        Variables.puntaje_P1 += 1

    # Reiniciar la pelota
    if Variables.pelotaX < 1 or Variables.pelotaX > Variables.ancho_cancha:

        Variables.pelotaX = 20
        Variables.pelotaY = 8
        Variables.velX = -Variables.velX
        Variables.velY = 1