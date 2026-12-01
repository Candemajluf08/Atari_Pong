import Variables

#Marcador P2
if Variables.pelotaX < 1:
    Variables.puntaje_P2 = Variables.puntaje_P2 + 1

#Marcador P1
if Variables.pelotaX > Variables.ancho_cancha:
    Variables.puntaje_P1 = Variables.puntaje_P1 + 1
    
#Reiniciar la pelota después de que se haya anotado.
if Variables.pelotaX < 1 or Variables.pelotaX > Variables.ancho_cancha:
    Variables.pelotaX = 20
    Variables.pelotaY = 8
    Variables.velX = - Variables.velX
    Variables.velY = 12