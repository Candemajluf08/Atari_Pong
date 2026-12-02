import Variables
import msvcrt

def mover_paletas():

    while msvcrt.kbhit():

        tecla = msvcrt.getch()

        # Jugador 1
        if tecla.lower() == b"w" and Variables.cen_pal1 > 2:
            Variables.cen_pal1 -= 1

        elif tecla.lower() == b"s" and Variables.cen_pal1 < Variables.altura_cancha - 1:
            Variables.cen_pal1 += 1

        # Jugador 2
        if tecla == b"\xe0" or tecla == b"\x00":

            tecla = msvcrt.getch()

            if tecla == b"H" and Variables.cen_pal2 > 2:
                Variables.cen_pal2 -= 1

            elif tecla == b"P" and Variables.cen_pal2 < Variables.altura_cancha - 1:
                Variables.cen_pal2 += 1

        # Salir del juego
        elif tecla == b"\x1b":
            return False

    return True