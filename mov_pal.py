import Variables
import msvcrt

def mover_paletas():

    while msvcrt.kbhit():

        tecla = msvcrt.getwch()

        # Jugador 1
        if tecla == "w" and Variables.cen_pal1 > 2:
            Variables.cen_pal1 -= 1

        elif tecla == "s" and Variables.cen_pal1 < Variables.altura_cancha - 1:
            Variables.cen_pal1 += 1

        # Jugador 2
        elif tecla == "\xe0" or tecla == "\x00":

            tecla = msvcrt.getwch()

            if tecla == "H" and Variables.cen_pal2 > 2:
                Variables.cen_pal2 -= 1

            elif tecla == "P" and Variables.cen_pal2 < Variables.altura_cancha - 1:
                Variables.cen_pal2 += 1

        elif tecla == "\x1b":
            return False

    return True
