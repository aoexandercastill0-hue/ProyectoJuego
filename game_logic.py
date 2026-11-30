t = [""] * 10
i = 1
for x in range(9):
    t[i] = " "
    i = i + 1

jugadas = 0
gana = 0
turno = "X"
nombreX = "jugador 1"
nombreO = "jugador 2"
actual = ""
valida = False
mensaje = ""

if nombreX.isdigit():
    mensaje = "Introduzca caracteres válidos (letras)"
else:
    if len(nombreX) >= 1 and len(nombreX) <= 15:
        valida = True
    else:
        mensaje = "cantidad inválida de caracteres"

if nombreO.isdigit():
    mensaje = "Introduzca caracteres válidos (letras)"
else:
    if len(nombreO) >= 1 and len(nombreO) <= 15:
        valida = True
    else:
        mensaje = "cantidad inválida de caracteres"

casilla = "1"

if casilla.isdigit():
    casilla = int(casilla)
    if casilla >= 1 and casilla <= 9 and t[casilla] == " ":
        valida = True
    else:
        mensaje = "La casilla esta ocupada o fuera de rango"
else:
    mensaje = "Ingrese un número"

if valida:
    if turno == "X":
        actual = nombreX
    else:
        actual = nombreO

    t[casilla] = turno
    jugadas = jugadas + 1

    linea = turno + turno + turno
    if (
        (t[1] + t[2] + t[3] == linea)
        or (t[4] + t[5] + t[6] == linea)
        or (t[7] + t[8] + t[9] == linea)
        or (t[1] + t[4] + t[7] == linea)
        or (t[2] + t[5] + t[8] == linea)
        or (t[3] + t[6] + t[9] == linea)
        or (t[1] + t[5] + t[9] == linea)
        or (t[3] + t[5] + t[7] == linea)
    ):
        gana = 1
    else:
        gana = 0

    if gana == 0:
        if turno == "X":
            turno = "O"
            actual = nombreO
        else:
            turno = "X"
            actual = nombreX

    elif gana == 1:
        mensaje = "Gana " + actual
    elif jugadas == 9 and gana == 0:
        mensaje = "Empate"
