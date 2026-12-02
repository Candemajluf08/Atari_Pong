import Variables

def Dibujar():

    print(f"Jugador 1: {Variables.puntaje_P1} | Jugador 2: {Variables.puntaje_P2}")
    print("+" + "-" * Variables.ancho_cancha + "+")

    for y in range(1, Variables.altura_cancha + 1):
        fila = "|"

        for x in range(1, Variables.ancho_cancha + 1):
            caracter = " "

            # Paleta izquierda
            if x == 1 and y >= Variables.cen_pal1 - 1 and y <= Variables.cen_pal1 + 1:
                caracter = "#"

            # Paleta derecha
            if x == Variables.ancho_cancha and y >= Variables.cen_pal2 - 1 and y <= Variables.cen_pal2 + 1:
                caracter = "#"

            # Pelota
            if x == Variables.pelotaX and y == Variables.pelotaY:
                caracter = "O"

            fila = fila + caracter

        print(fila + "|")

    print("+" + "-" * Variables.ancho_cancha + "+")


