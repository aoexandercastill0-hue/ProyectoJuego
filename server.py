import socket
import time
while True:
    nombrex = input("Introdusca el nombre del jugador 1 (Servidor - X): ")
    if nombrex.isdigit():
        print("Introduzca caracteres válidos (letras)")
    elif not (1 <= len(nombrex) <= 15):
        print("cantidad inválida de caracteres")
    else:
        print("Bienvenido " + nombrex)
        break
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(("0.0.0.0", 5000))
servidor.listen(1)
print("Esperando al jugador 2 (Cliente) en el puerto 5000")

conexion, direccion = servidor.accept()
print("Jugador 2 conectado desde:", direccion)

nombreO = conexion.recv(1024).decode()
print("Jugador 2 es: " + nombreO)
conexion.send(("Bienvenido " + nombreO).encode())

t = [""]*10
i = 1
for x in range(9):
    t[i] = " "
    i = i + 1

jugadas = 0
gana = 0
turno = "X"
actual = nombrex

while gana != 1 and jugadas != 9:
    tablero_texto = (
    t[1]
    + "|"
    + t[2]
    + "|"
    + t[3]
    + "\n"
    + t[4]
    + "|"
    + t[5]
    + "|"
    + t[6]
    + "\n"
    + t[7]
    + "|"
    + t[8]
    + "|"
    + t[9]
    )
    print("\n" + tablero_texto)

    if turno == "X":
        actual = nombrex
        print("Turno de " + actual + "(Tu)")

        casilla_valida = False 
        while not casilla_valida:
            casilla = input("Ingrese una casilla de (1-9): ")
            if casilla.isdigit():
                casilla = int(casilla)
                if casilla >= 1 and casilla <= 9 and t[casilla] == " ":
                    casilla_valida = True
                else:
                    print("La casilla esta ocupada o fuera de rango")
            else:
                print("Ingrese un número")
    else: 
        actual = nombreO
        print("Turno de " + actual + "(Esperando jugador por red)")
        conexion.send("Tu_turno".encode())

        casilla_valida = False
        while not casilla_valida:
            casilla_recibida = conexion.recv(1024).decode()
            if casilla_recibida.isdigit():
                casilla = int(casilla_recibida)
                if casilla >= 1 and casilla <= 9 and t[casilla] == " ":
                    casilla_valida = True
                    conexion.send("Flipante".encode())
                else:
                    conexion.send(
                        "La casilla esta ocupada o fuera de rango".encode()
                    )
            else:
                conexion.send("Ingrese un numero".encode())

    t[casilla] = turno
    jugadas = jugadas + 1

    linea = turno + turno + turno
    if(
        (t[1] + t[2] + t[3] == linea)
        or ( t[4] + t[5] + t[6] == linea)
        or ( t[7] + t[8] + t[9] == linea)
        or ( t[1] + t[4] + t[7] == linea)
        or (t[2] + t[5] + t[8] == linea)
        or (t[3] + t[6] + t[9] == linea)
        or (t[1] + t[5] + t[9] == linea)
        or (t[3] + t[5] + t[7] == linea)
    ):
        gana = 1
    else:
        gana = 0
    tablero_texto = (
        t[1]
        + "|"
        + t[2]
        + "|"
        + t[3]
        + "\n"
        + t[4]
        + "|"
        + t[5]
        + "|"
        + t[6]
        + "\n"
        + t[7]
        + "|"
        + t[8]
        + "|"
        + t[9]
    )
    time.sleep(0.1)
    conexion.send(("Tablero\n" + tablero_texto).encode())

    if gana == 0:
        if turno == "X":
            turno = "O"
        else:
            turno = "X"

tablero_texto = (
    t[1]
    + "|"
    + t[2]
    + "|"
    + t[3]
    + "\n"
    + t[4]
    + "|"
    + t[5]
    + "|"
    + t[6]
    + "\n"
    + t[7]
    + "|"
    + t[8]
    + "|"
    + t[9]
)
print("\n" + tablero_texto)

if gana == 1:
    mensaje_final = "Gana " + actual
else:
    mensaje_final = "Empate"

print(mensaje_final)
time.sleep(0.1)
conexion.send(("Fin|" + mensaje_final).encode())

conexion.close()
servidor.close()         