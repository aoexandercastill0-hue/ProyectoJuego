while True:
    print("1. Jugar │ 2. Salir")
    opcion = input("Ingrese el número de la opción que desea realizar: ")
    if opcion == "1":

        while True:
            nombreX = input("Introduzca el nombre del jugador 1: ")
            if nombreX.isdigit():
                print("Introduzca caracteres válidos (letras)")
            elif not (1 <= len(nombreX) <= 15):
                print("cantidad inválida de caracteres")
            else:
                print("Bienvenido " + nombreX)
                break
        while True:
            nombreO = input("Introduzca el nombre del jugador 2: ")
            if nombreO.isdigit():
                print("Introduzca caracteres válidos (letras)")
            elif not (1 <= len(nombreO) <= 15):
                print("cantidad inválida de caracteres")
            else:
                print("Bienvenido " + nombreO)
                break
        t = [""] * 10
        i = 1

        for x in range(9):
            t[i] = " "
            i = i + 1

        jugadas = 0
        gana = 0
        turno = "X"
        actual = nombreX

        while gana != 1 and jugadas != 9:  # RF-06, RF-08
            print(t[1] + "|" + t[2] + "|" + t[3])
            print(t[4] + "|" + t[5] + "|" + t[6])
            print(t[7] + "|" + t[8] + "|" + t[9])

            if turno == "X":
                actual = nombreX
            else:
                actual = nombreO
            print("Turno de " + actual)

            casilla_valida = False
            while not casilla_valida:
                numero = False

                while not numero:
                    casilla = input("Ingrese una casilla de (1-9): ")  # RF-05
                    if casilla.isdigit():
                        casilla = int(casilla)
                        numero = True
                    else:
                        print("Ingrese un número")

                if casilla >= 1 and casilla <= 9 and t[casilla] == " ":
                    casilla_valida = True
                else:
                    print("La casilla esta ocupada o fuera de rango")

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
                else:
                    turno = "X"
        print(t[1] + "|" + t[2] + "|" + t[3])  # RF-03
        print(t[4] + "|" + t[5] + "|" + t[6])
        print(t[7] + "|" + t[8] + "|" + t[9])

        if gana == 1:  # RF-07, RF-08
            print("Gana " + actual)
        else:
            print("Empate")

    elif opcion == "2":
        break
    else:
        print("Ingrese una opción válida")
