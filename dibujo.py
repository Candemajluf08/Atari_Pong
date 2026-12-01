import Variables

print("Jugador 1: ", Variables.puntaje_P1, " | Jugador 2: ", Variables.puntaje_P2) #Marcador
print("+" + "-" * Variables.ancho_cancha + "+") #Borde superior

for y in range(1, Variables.altura_cancha + 1): #Bordes laterales
    fila = "|"

    for x in range(1, Variables.ancho_cancha + 1): #aire
        caracter = " "

        # Paleta izq
        if x == 1 and y >= Variables.cen_pal1 - 1 and y <= Variables.cen_pal1 + 1:
            caracter = "#"

        # Paleta der
        if x == Variables.ancho_cancha and y >= Variables.cen_pal2 - 1 and y <= Variables.cen_pal2 + 1:
            caracter = "#"

        # Pelota
        if x == Variables.pelotaX and y == Variables.pelotaY:
            caracter = "O"

        fila = fila + caracter

    print(fila + "|")

print("+" + "-" * Variables.ancho_cancha + "+") #Borde inferior

