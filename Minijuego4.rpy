
default tablero3_tamano = 10
default casilla3_size = 100

default jugador3_x = 0
default jugador3_y = 0

default objetivo3_x = 9
default objetivo3_y = 9

default enemigo3_x = 4
default enemigo3_y = 4

default enemigo3b_x = 6
default enemigo3b_y = 5

default turnos_jugador3 = 0

default obstaculos3 = [
    (2,1), (3,1), (4,1),
    (2,2),
    (5,2), (6,2), (7,2),
    (1,4), (2,4), (3,4),
    (6,4), (7,4), (8,4),
    (3,6), (4,6), (5,6),
    (1,7), (2,7),
    (7,7), (7,8)

]


label minijuego3_tablero:

    $ jugador3_x = 0
    $ jugador3_y = 0

    $ enemigo3_x = 4
    $ enemigo3_y = 4

    $ enemigo3b_x = 6
    $ enemigo3b_y = 5

    $ turnos_jugador3 = 0

    call screen tablero_minijuego3

    return


screen tablero_minijuego3():

    modal True

    add Solid("#101010")

    fixed:

        xpos 460
        ypos 40

        for y in range(tablero3_tamano):
            for x in range(tablero3_tamano):

                add Transform("images/tablero/casilla.png", xysize=(casilla3_size, casilla3_size)):
                    xpos x * casilla3_size
                    ypos y * casilla3_size

        for y in range(tablero3_tamano):
            for x in range(tablero3_tamano):

                if es_obstaculo3(x, y):

                    add Transform("images/tablero/Casilla_Obstaculo.png", xysize=(casilla3_size, casilla3_size)):
                        xpos x * casilla3_size
                        ypos y * casilla3_size

        for y in range(tablero3_tamano):
            for x in range(tablero3_tamano):

                if es_movimiento_valido_jugador3(x, y):

                    add Transform("images/tablero/Casilla_Moverse.png", xysize=(casilla3_size, casilla3_size)):
                        xpos x * casilla3_size
                        ypos y * casilla3_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla3_size, casilla3_size)):
            xpos enemigo3_x * casilla3_size
            ypos enemigo3_y * casilla3_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla3_size, casilla3_size)):
            xpos enemigo3b_x * casilla3_size
            ypos enemigo3b_y * casilla3_size

        add Transform("images/tablero/Casilla_Jugador.png", xysize=(casilla3_size, casilla3_size)):
            xpos jugador3_x * casilla3_size
            ypos jugador3_y * casilla3_size

        for y in range(tablero3_tamano):
            for x in range(tablero3_tamano):

                if es_zona_peligro3(x, y):

                    add Transform("images/tablero/Casilla_Peligro.png", xysize=(casilla3_size, casilla3_size)):
                        xpos x * casilla3_size
                        ypos y * casilla3_size

        add Transform("images/tablero/Casilla_Objetivo.png", xysize=(casilla3_size, casilla3_size)):
            xpos objetivo3_x * casilla3_size
            ypos objetivo3_y * casilla3_size

        for y in range(tablero3_tamano):
            for x in range(tablero3_tamano):

                button:
                    xpos x * casilla3_size
                    ypos y * casilla3_size
                    xsize casilla3_size
                    ysize casilla3_size
                    background None

                    action Function(mover_jugador3, x, y)


init python:

    def es_obstaculo3(x, y):
        return (x, y) in obstaculos3


    def es_movimiento_valido_jugador3(x, y):

        return (
            abs(x - jugador3_x) <= 1
            and abs(y - jugador3_y) <= 1
            and not (x == jugador3_x and y == jugador3_y)
            and not es_obstaculo3(x, y)
        )


    def es_zona_peligro3(x, y):

        peligro_enemigo_rey = (
            abs(x - enemigo3_x) <= 1
            and abs(y - enemigo3_y) <= 1
            and not (x == enemigo3_x and y == enemigo3_y)
        )

        peligro_enemigo_recto = (
            abs(x - enemigo3b_x) + abs(y - enemigo3b_y) == 1
        )

        return (
            (peligro_enemigo_rey or peligro_enemigo_recto)
            and not es_obstaculo3(x, y)
        )


    def mover_enemigo_rey3():

        global enemigo3_x
        global enemigo3_y

        movimientos = [
            (-1, -1), (0, -1), (1, -1),
            (-1,  0),          (1,  0),
            (-1,  1), (0,  1), (1,  1)
        ]

        mejor_x = enemigo3_x
        mejor_y = enemigo3_y
        mejor_distancia = abs(jugador3_x - enemigo3_x) + abs(jugador3_y - enemigo3_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo3_x + dx
            nuevo_y = enemigo3_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero3_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero3_tamano:
                continue

            if es_obstaculo3(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador3_x - nuevo_x) + abs(jugador3_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo3_x = mejor_x
        enemigo3_y = mejor_y


    def mover_enemigo_recto3():

        global enemigo3b_x
        global enemigo3b_y

        movimientos = [
            (0, -1),
            (-1, 0),
            (1, 0),
            (0, 1)
        ]

        mejor_x = enemigo3b_x
        mejor_y = enemigo3b_y
        mejor_distancia = abs(jugador3_x - enemigo3b_x) + abs(jugador3_y - enemigo3b_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo3b_x + dx
            nuevo_y = enemigo3b_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero3_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero3_tamano:
                continue

            if es_obstaculo3(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador3_x - nuevo_x) + abs(jugador3_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo3b_x = mejor_x
        enemigo3b_y = mejor_y


    def mover_jugador3(x, y):

        global jugador3_x
        global jugador3_y
        global turnos_jugador3

        if es_obstaculo3(x, y):
            return

        distancia_x = abs(x - jugador3_x)
        distancia_y = abs(y - jugador3_y)

        if distancia_x <= 1 and distancia_y <= 1:

            jugador3_x = x
            jugador3_y = y

            if jugador3_x == objetivo3_x and jugador3_y == objetivo3_y:

                renpy.hide_screen("tablero_minijuego3")
                renpy.show_screen("pantalla_victoria_minijuego3")
                return

            if es_zona_peligro3(jugador3_x, jugador3_y):

                renpy.hide_screen("tablero_minijuego3")
                renpy.show_screen("pantalla_derrota_minijuego3")
                return

            turnos_jugador3 += 1

            if turnos_jugador3 % 4 == 0:
                mover_enemigo_rey3()

            if turnos_jugador3 % 2 == 0:
                mover_enemigo_recto3()

            if jugador3_x == enemigo3_x and jugador3_y == enemigo3_y:

                renpy.hide_screen("tablero_minijuego3")
                renpy.show_screen("pantalla_derrota_minijuego3")
                return

            if jugador3_x == enemigo3b_x and jugador3_y == enemigo3b_y:

                renpy.hide_screen("tablero_minijuego3")
                renpy.show_screen("pantalla_derrota_minijuego3")
                return

            if es_zona_peligro3(jugador3_x, jugador3_y):

                renpy.hide_screen("tablero_minijuego3")
                renpy.show_screen("pantalla_derrota_minijuego3")
                return

            renpy.restart_interaction()


screen pantalla_victoria_minijuego3():

    modal True

    on "show" action [
        SetVariable("minijuego3_completado", True),
        SetVariable("ubicacion_desbloqueada", True)
    ]

    add "VictoriaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_victoria_minijuego3"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]


screen pantalla_derrota_minijuego3():

    modal True

    add "DerrotaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_derrota_minijuego3"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]