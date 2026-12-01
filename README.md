# TRES EN RAYA

Proyecto integrador de primer nivel · Lógica de Programación · UIDE · Paralelo B

Juego por turnos para dos jugadores con modo local y, un modo multijugador cliente-servidor en red LAN.

## Integrantes

- Christopher Barreno
- Marcos Castillo
- Ismael Moya

## Cómo ejecutarlo

Requiere Python 3. Desde la carpeta del repositorio:

```
python juego.py          (partida completa)
python game_logic.py     (lógica del juego, y sus funciones)
python server.py         (Jugador 1 - X; ejecuta primero el programa)
python cliente.py        (Jugador 2 - O; en otro terminal, ejecuta el programa al tener
el servidor encendido)
```

## Estructura del repositorio

| Archivo | Qué hace | Estado |
|---|---|---|
| `juego.py` | Es la parte donde se ejecuta una partida completa de modo local, utilizando todas las funciones y validaciones y siendo funcional. | Terminado |
| `game_logic.py` | Es la parte encargada de revisar toda la parte lógica y que se encarga de verificar si el espacio de una ficha está disponible para jugar o si se necesita ocupar otro espacio(DF2). Tambien verifica el final de la partida, comprueba si durante la partida, el usuario no ha logrado completar 3 ficha en una fila y en caso de hacerlo mostrar el mensaje de ganador(DF3). Es decir que se encarga de toda la lógica detrás del juego.py sin utilizar input ni print, solo asignando variables para no generar errores | Terminado |
| `server.py` | Es el encargado de abrir un socket TCP en el puerto 5000 ("0.0.0.0"), esperará al jugador 2, controla los turnos, valida las jugadas recibidas, verifica si hay ganador o empate y envia el estado actualizado al cliente | Terminado |
| `client.py` | Se conecta al servidor mediante una dirección IP asignada y mediante el puerto, envía el nombre del jugador 2 y continua con el programa según la configuración del servidor, recibe el tablero actualizado por parte del servidor y envía la casilla seleccionada cuando es su turno para que un nuevo tablero actualizado pueda ser recibido por el servidor. | Terminado |
| `diseno/` | Diagramas `.rap` de la Fase 2 | Subido |

## Tabla

| Función | Archivo | Recibe | Devuelve | Diagrama de la fase 2 |
|---|---|---|---|---|
| Inicializar tablero | game_logic.py | 9 posiciones | Lista t con las casillas del 1 al 9 vacía | DF2 (Validación de la jugada) |
| Validar nombres | game_logic.py | nombreX, nombreO | Actualiza "válida" o manda un mensaje de error | DF2 (Validación de jugada) | 
| Cambiar turno | game_logic.py | gana, turno, nombreX, nombreO | Actualiza "turno" y "actual" cuando "gana = 0" | DF1 (Partida completa)

## Del diseño al código

| Diagrama de la Fase 2 | Archivo y líneas | Qué cambió al traducirlo |
|---|---|---|
| DF1 Partida completa | `juego.py`, líneas 1-99 | En RAPTOR usamos la variable while para repetir el menú y que esta salga en el momento que el resultado sea false. En python usamos la variable while True para que el menú pueda seguir repitiendose hasta que exista la opción de salir o break. Mediante el uso de input() se guarda lo que los jugadores escriben mediante texto, comparandose de esta manera con "1" y no con el número uno en el momento del bucle, y para la opción jugar en este caso se implementó una partida completa, pidiendo el nombre al usuario, que en este caso en el diagrama simplemente se utilizaba dos bucles que hasta que sean letras y su longitud sea mayor a 1 y menor a 15 funcione, así mismo para el nombre del segundo jugador. Posterior en el diagrama se crea espacios en blancos utilizando un bucle, y guardándolo en una variable, en este caso en python se creo una lista con un bucle for para crear los espacios en blancos, para la validacion de casillas, en el diagrama se utilizaba bucles con condiciones, en este caso de igual forma se utiliza en python bucles pero para hacerlo más sencillo se utilizo variables con valores booleanos, a partir de ahi el diagrama funciona igual que el cosdigo comparando los resultados para determinar el ganador, y asignando el saiguiente turno mediante un if. |
| DF2 Validación de la jugada | `game_logic.py`, líneas 1-41 |En Raptor se utilizo bucles con imput para poder validar la casilla y posterior seguir a la jugada, en python se realizo todas las validaciones y la estructura del juego sin ningún input ni print, así para tener la lógica del juego, y las funciones que va a realizar, por ello para que sea entendible y no ocurra errores, se coloco valores a las variables que sirven de ejemplo. La validación de nombre y casilla se utilizo selecciones con variables booleanas, de igual forma para la validación de casillas, y se añadió la lógica que tendrá la partida. |
| DF3 Fin de la partida | `game_logic.py`, líneas 43-78 | En el diagrama el cilo termina cuando gana == 1 or jugadas == 9, ya que en python el while funciona al revés, al pasarlo al código lo cambiamos a while gana !=  1 and jugadas != 9. También se agregaran variables al inicio como lo son: actual, jugador1 y jugador2 y también colocamos que si un jugador escribe algo que no es un número, y valga 0 con el fin que el programa no se caiga debido a esto. Adicional se añadió una demostración del tablero para que cada casilla tenga su espacio. |

## Cambios desde la fase 3

- 'juego.py': la opción "Jugar" ya no solo imprime la palabra "Juego". Ahora ya pide los nombres de los dos jugadores, crea el tablero y ejecuta la partida completa mediante el uso de turnos (DF1), hace uso de la validación de casillas (DF2) y en cada aronda detecta si hay un ganado o empate (DF3).
- Se creó 'server.py': en este el jugador 1 (X) abre un socket en el puerto 5000 y con esto espera a que el jugador 2 se conecte al servidor para empezar a ejecutar el programa, se juega sus turnos por consola y se recibe la respuesta del jugador O mediante la red.
- Se creó 'cliente.py': el jugador 2 (O) se conecta a la IP indicada, en este caso usamos 127.0.0.1 por defecto, el cliente envía su nombre, recibe y muestra el tablero actualizado y envía la casilla elegida hacia el servidor cuando es su turno.
- El 'server.py': se encarga de calidar la casilla recibida, verificando que sea un número entre 1 y 9 y que su debida casilla esté libre, en caso contrario muestra un mensaje de error.
- Se agregó 'time.sleep(0.1)' en el servidor para que los dos mensajes seguidos no lleguen juntos al momento de que los datos o el mensaje llegue a la otra cmputadora.
- Conectamos el 'server.py' y el 'cliente.py' para que logren entenderse mediante mensajes fijos: usamos "Tablero" para que se mande el tablero, "tu_turno" para avisarle al cliente que le toca jugar, "Flipante" para mencionar que la jugada fue válida, un mensjae de error en caso que la casilla sea incorrecta y "Fin" junto al resultado cuando la partida se de por finalizada.

## Video explicativo

[https://youtu.be/flracy9UQKM] (máximo 5 minutos: el menú, la validación con una jugada inválida, el fin de la partida y cómo
tradujimos un diagrama a código).

[https://youtu.be/D0BsufQf_ek] (una partida completa con una jugada inválida y la explicación de dos funciones de game_logic.py. Participan todos los integrantes.)

## Licencia

Este proyecto se distribuye bajo la licencia [MIT]. El texto completo está en el archivo `LICENSE`.

## Declaración de autoría

Declaramos que el código de este repositorio fue escrito por los integrantes del equipo, salvo los recursos
citados en la sección «Créditos».

## Créditos

| Recurso (código, librería, imagen…) | Autor o fuente | Dónde se usa | Licencia |
|---|---|---|---|
| Pygame | Comunidad de Pygame (originalmente Pete Shinners) | Ventana gráfica, menú de selección de modo(local/en linea) y tablero | LGPL |
| Socket | Python Software Foundation (biblioteca estándar de Python) | Conexión cliente-servidor y envío de jugadas en el modo en línea | PSF License |
| Threading | Python Software Foundation (biblioteca estándar de Python) | Recepción de datos de red en segundo plano sin congelar la ventana gráfica | PSF License |
| Time | Python Software Foundation (biblioteca estándar de Python) | Pausas breves (time.sleep(0.1)) en server.py para evitar que los paquetes consecutivos de tablero y fin de partida se concatenen en el buffer TCP | PSF License |
### Uso de IA

<!-- Si no usaron IA, escriban: «No se usaron herramientas de IA». -->

| Herramienta | Para qué la usamos | Qué revisamos o cambiamos nosotros |
|---|---|---|
| GEMINI IA | Ayudó a corregir validaciones en ciertos while que daba error. | Cambiamos ciertos while que nos producía un error lógico al momento de ejecutar el programa. |
| Claude | Nos ayudó a realizar el server.py y el cliente.py, otorgando los import que necesitamos y ciertas partes del código que nosotros desconociamos como funcionaba | Revisamos en base a nuestro poco conocimiento sobre programación para juegos online, y cambiamos ciertas partes del juego las cuales daban error al escribir el programa, |

## Cambios realizados en el Servidor ("server.py")
* Se programo "server.py" usando la librería "socket" (TCP, puerto 5000) y "time" para recibir la conexion en la red lan ("0.0.0.0").
*  Controla los turnos entre el Jugador 1 (local) y el Jugador 2 (cliente), valida las jugadas remotas para que no se ingresen letras o casillas ocupadas, y envía el tablero actualizado tras cada movimiento.

## Uso de IA (Servidor)
*  **Herramienta:** Gemini IA.
*  **Para qué se usó:** Estructura el envío y recepción del mensaje TCP ("send" y "recv") y las pausas ("time.sleep").
*  **Qué revisamos:** Probamos la conexión en consola y adaptamos las variables ("t", "gana", "jugadas") al código base del equipo. 
