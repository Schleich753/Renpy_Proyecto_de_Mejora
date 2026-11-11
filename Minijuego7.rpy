
default tablero6_tamano = 11
default casilla6_size = 90

default jugador6_x = 0
default jugador6_y = 10

default objetivo6_x = 10
default objetivo6_y = 0

default enemigo6_x = 5
default enemigo6_y = 5

default enemigo6b_x = 7
default enemigo6b_y = 6

default enemigo6c_x = 5
default enemigo6c_y = 3

default turnos_jugador6 = 0

default obstaculos6 = [
    (2,1), (3,1), (8,1),
    (1,2), (5,2), (9,2),
    (3,3), (4,3), (7,3),
    (6,4),
    (5,4),
    (1,5), (2,5), (8,5), (9,5),
    (3,6), (7,6),
    (1,7), (5,7), (6,7), (9,7),
    (5,8),
    (2,9), (3,9), (7,9), (8,9)
]


label minijuego6_tablero:

    $ jugador6_x = 0
    $ jugador6_y = 10

    $ enemigo6_x = 5
    $ enemigo6_y = 5

    $ enemigo6b_x = 7
    $ enemigo6b_y = 6

    $ enemigo6c_x = 3
    $ enemigo6c_y = 3

    $ turnos_jugador6 = 0

    call screen tablero_minijuego6

    return


screen tablero_minijuego6():

    modal True

    add Solid("#101010")

    fixed:

        xpos 465
        ypos 45

        for y in range(tablero6_tamano):
            for x in range(tablero6_tamano):

                add Transform("images/tablero/casilla.png", xysize=(casilla6_size, casilla6_size)):
                    xpos x * casilla6_size
                    ypos y * casilla6_size

        for y in range(tablero6_tamano):
            for x in range(tablero6_tamano):

                if es_obstaculo6(x, y):

                    add Transform("images/tablero/Casilla_Obstaculo.png", xysize=(casilla6_size, casilla6_size)):
                        xpos x * casilla6_size
                        ypos y * casilla6_size

        for y in range(tablero6_tamano):
            for x in range(tablero6_tamano):

                if es_movimiento_valido_jugador6(x, y):

                    add Transform("images/tablero/Casilla_Moverse.png", xysize=(casilla6_size, casilla6_size)):
                        xpos x * casilla6_size
                        ypos y * casilla6_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla6_size, casilla6_size)):
            xpos enemigo6_x * casilla6_size
            ypos enemigo6_y * casilla6_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla6_size, casilla6_size)):
            xpos enemigo6b_x * casilla6_size
            ypos enemigo6b_y * casilla6_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla6_size, casilla6_size)):
            xpos enemigo6c_x * casilla6_size
            ypos enemigo6c_y * casilla6_size

        add Transform("images/tablero/Casilla_Jugador.png", xysize=(casilla6_size, casilla6_size)):
            xpos jugador6_x * casilla6_size
            ypos jugador6_y * casilla6_size

        for y in range(tablero6_tamano):
            for x in range(tablero6_tamano):

                if es_zona_peligro6(x, y):

                    add Transform("images/tablero/Casilla_Peligro.png", xysize=(casilla6_size, casilla6_size)):
                        xpos x * casilla6_size
                        ypos y * casilla6_size

        add Transform("images/tablero/Casilla_Objetivo.png", xysize=(casilla6_size, casilla6_size)):
            xpos objetivo6_x * casilla6_size
            ypos objetivo6_y * casilla6_size

        for y in range(tablero6_tamano):
            for x in range(tablero6_tamano):

                button:
                    xpos x * casilla6_size
                    ypos y * casilla6_size
                    xsize casilla6_size
                    ysize casilla6_size
                    background None

                    action Function(mover_jugador6, x, y)


init python:

    def es_obstaculo6(x, y):
        return (x, y) in obstaculos6


    def es_movimiento_valido_jugador6(x, y):

        return (
            abs(x - jugador6_x) <= 1
            and abs(y - jugador6_y) <= 1
            and not (x == jugador6_x and y == jugador6_y)
            and not es_obstaculo6(x, y)
        )


    def linea_libre_torre6(x, y):

        if x == enemigo6c_x:

            paso = 1 if y > enemigo6c_y else -1

            for yy in range(enemigo6c_y + paso, y, paso):
                if es_obstaculo6(x, yy):
                    return False

            return True

        if y == enemigo6c_y:

            paso = 1 if x > enemigo6c_x else -1

            for xx in range(enemigo6c_x + paso, x, paso):
                if es_obstaculo6(xx, y):
                    return False

            return True

        return False


    def es_zona_peligro6(x, y):

        peligro_rey = (
            abs(x - enemigo6_x) <= 1
            and abs(y - enemigo6_y) <= 1
            and not (x == enemigo6_x and y == enemigo6_y)
        )

        peligro_recto = (
            abs(x - enemigo6b_x) + abs(y - enemigo6b_y) == 1
        )

        peligro_torre = (
            (x == enemigo6c_x or y == enemigo6c_y)
            and not (x == enemigo6c_x and y == enemigo6c_y)
            and linea_libre_torre6(x, y)
        )

        return (
            (peligro_rey or peligro_recto or peligro_torre)
            and not es_obstaculo6(x, y)
        )
    
        
    def mover_enemigo_rey6():

        global enemigo6_x
        global enemigo6_y

        movimientos = [
            (-1, -1), (0, -1), (1, -1),
            (-1,  0),          (1,  0),
            (-1,  1), (0,  1), (1,  1)
        ]

        mejor_x = enemigo6_x
        mejor_y = enemigo6_y
        mejor_distancia = abs(jugador6_x - enemigo6_x) + abs(jugador6_y - enemigo6_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo6_x + dx
            nuevo_y = enemigo6_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero6_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero6_tamano:
                continue

            if es_obstaculo6(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador6_x - nuevo_x) + abs(jugador6_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo6_x = mejor_x
        enemigo6_y = mejor_y


    def mover_enemigo_recto6():

        global enemigo6b_x
        global enemigo6b_y

        movimientos = [
            (0, -1),
            (-1, 0),
            (1, 0),
            (0, 1)
        ]

        mejor_x = enemigo6b_x
        mejor_y = enemigo6b_y
        mejor_distancia = abs(jugador6_x - enemigo6b_x) + abs(jugador6_y - enemigo6b_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo6b_x + dx
            nuevo_y = enemigo6b_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero6_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero6_tamano:
                continue

            if es_obstaculo6(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador6_x - nuevo_x) + abs(jugador6_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo6b_x = mejor_x
        enemigo6b_y = mejor_y


    def mover_enemigo_torre6():

        global enemigo6c_x
        global enemigo6c_y

        movimientos = [
            (0, -1),
            (-1, 0),
            (1, 0),
            (0, 1)
        ]

        mejor_x = enemigo6c_x
        mejor_y = enemigo6c_y
        mejor_distancia = abs(jugador6_x - enemigo6c_x) + abs(jugador6_y - enemigo6c_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo6c_x + dx
            nuevo_y = enemigo6c_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero6_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero6_tamano:
                continue

            if es_obstaculo6(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador6_x - nuevo_x) + abs(jugador6_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo6c_x = mejor_x
        enemigo6c_y = mejor_y


    def mover_jugador6(x, y):

        global jugador6_x
        global jugador6_y
        global turnos_jugador6

        if es_obstaculo6(x, y):
            return

        distancia_x = abs(x - jugador6_x)
        distancia_y = abs(y - jugador6_y)

        if distancia_x <= 1 and distancia_y <= 1:

            jugador6_x = x
            jugador6_y = y

            if jugador6_x == objetivo6_x and jugador6_y == objetivo6_y:

                renpy.hide_screen("tablero_minijuego6")
                renpy.show_screen("pantalla_victoria_minijuego6")
                return

            if es_zona_peligro6(jugador6_x, jugador6_y):

                renpy.hide_screen("tablero_minijuego6")
                renpy.show_screen("pantalla_derrota_minijuego6")
                return

            turnos_jugador6 += 1

            if turnos_jugador6 % 2 == 0:
                mover_enemigo_rey6()

            if turnos_jugador6 % 1 == 0:
                mover_enemigo_recto6()

            if turnos_jugador6 % 2 == 0:
                mover_enemigo_torre6()

            if jugador6_x == enemigo6_x and jugador6_y == enemigo6_y:

                renpy.hide_screen("tablero_minijuego6")
                renpy.show_screen("pantalla_derrota_minijuego6")
                return

            if jugador6_x == enemigo6b_x and jugador6_y == enemigo6b_y:

                renpy.hide_screen("tablero_minijuego6")
                renpy.show_screen("pantalla_derrota_minijuego6")
                return

            if jugador6_x == enemigo6c_x and jugador6_y == enemigo6c_y:

                renpy.hide_screen("tablero_minijuego6")
                renpy.show_screen("pantalla_derrota_minijuego6")
                return

            if es_zona_peligro6(jugador6_x, jugador6_y):

                renpy.hide_screen("tablero_minijuego6")
                renpy.show_screen("pantalla_derrota_minijuego6")
                return

            renpy.restart_interaction()


screen pantalla_victoria_minijuego6():

    modal True

    on "show" action [
        SetVariable("minijuego6_completado", True),
        SetVariable("redes_desbloqueadas", True)
    ]

    add "VictoriaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_victoria_minijuego6"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]


screen pantalla_derrota_minijuego6():

    modal True

    add "DerrotaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_derrota_minijuego6"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]