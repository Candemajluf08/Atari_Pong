import Variables

def mover_pelota():

    # Desplazamiento de la pelota
    Variables.pelotaX += Variables.velX
    Variables.pelotaY += Variables.velY

    # Rebote contra las paredes
    if Variables.pelotaY == 1 or Variables.pelotaY == Variables.altura_cancha:
        Variables.velY = -Variables.velY

    # Rebote contra la paleta izquierda
    if Variables.pelotaX == 1 and Variables.pelotaY >= Variables.cen_pal1 - 1 and Variables.pelotaY <= Variables.cen_pal1 + 1:
        Variables.velX = -Variables.velX

    # Rebote contra la paleta derecha
    if Variables.pelotaX == Variables.ancho_cancha and Variables.pelotaY >= Variables.cen_pal2 - 1 and Variables.pelotaY <= Variables.cen_pal2 + 1:
        Variables.velX = -Variables.velX