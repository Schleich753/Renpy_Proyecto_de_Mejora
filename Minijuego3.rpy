
default tablero2_tamano = 9
default casilla2_size = 110

default jugador2_x = 0
default jugador2_y = 0

default objetivo2_x = 8
default objetivo2_y = 8

default enemigo2_x = 4
default enemigo2_y = 4

default turnos_jugador2 = 0

default obstaculos2 = [
    (2, 1),
    (2, 2),
    (4, 1),
    (4, 2),
    (5, 2),

    (1, 4),
    (2, 4),
    (3, 4),
    (6, 4),
    (7, 4),

    (1, 6),
    (2, 6),
    (4, 6),
    (5, 6),

    (6, 7),
    (7, 7),

    (3, 1),
    (5, 5),
    (3, 7)
]


label minijuego2_tablero:

    $ jugador2_x = 0
    $ jugador2_y = 0

    $ enemigo2_x = 4
    $ enemigo2_y = 4

    $ turnos_jugador2 = 0

    call screen tablero_minijuego2

    return


screen tablero_minijuego2():

    modal True

    add Solid("#101010")

    fixed:

        xpos 465
        ypos 45

        for y in range(tablero2_tamano):
            for x in range(tablero2_tamano):

                add Transform("images/tablero/casilla.png", xysize=(casilla2_size, casilla2_size)):
                    xpos x * casilla2_size
                    ypos y * casilla2_size

        for y in range(tablero2_tamano):
            for x in range(tablero2_tamano):

                if es_obstaculo2(x, y):

                    add Transform("images/tablero/Casilla_Obstaculo.png", xysize=(casilla2_size, casilla2_size)):
                        xpos x * casilla2_size
                        ypos y * casilla2_size

        for y in range(tablero2_tamano):
            for x in range(tablero2_tamano):

                if es_movimiento_valido_jugador2(x, y):

                    add Transform("images/tablero/Casilla_Moverse.png", xysize=(casilla2_size, casilla2_size)):
                        xpos x * casilla2_size
                        ypos y * casilla2_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla2_size, casilla2_size)):
            xpos enemigo2_x * casilla2_size
            ypos enemigo2_y * casilla2_size

        add Transform("images/tablero/Casilla_Jugador.png", xysize=(casilla2_size, casilla2_size)):
            xpos jugador2_x * casilla2_size
            ypos jugador2_y * casilla2_size

        for y in range(tablero2_tamano):
            for x in range(tablero2_tamano):

                if es_zona_peligro2(x, y):

                    add Transform("images/tablero/Casilla_Peligro.png", xysize=(casilla2_size, casilla2_size)):
                        xpos x * casilla2_size
                        ypos y * casilla2_size

        add Transform("images/tablero/Casilla_Objetivo.png", xysize=(casilla2_size, casilla2_size)):
            xpos objetivo2_x * casilla2_size
            ypos objetivo2_y * casilla2_size

        for y in range(tablero2_tamano):
            for x in range(tablero2_tamano):

                button:
                    xpos x * casilla2_size
                    ypos y * casilla2_size
                    xsize casilla2_size
                    ysize casilla2_size
                    background None

                    action Function(mover_jugador2, x, y)


init python:

    def es_obstaculo2(x, y):
        return (x, y) in obstaculos2


    def es_movimiento_valido_jugador2(x, y):

        return (
            abs(x - jugador2_x) <= 1
            and abs(y - jugador2_y) <= 1
            and not (x == jugador2_x and y == jugador2_y)
            and not es_obstaculo2(x, y)
        )


    def es_zona_peligro2(x, y):

        return (
            abs(x - enemigo2_x) <= 1
            and abs(y - enemigo2_y) <= 1
            and not (x == enemigo2_x and y == enemigo2_y)
            and not es_obstaculo2(x, y)
        )


    def mover_enemigo_rey2():

        global enemigo2_x
        global enemigo2_y
        global jugador2_x
        global jugador2_y

        movimientos = [
            (-1, -1), (0, -1), (1, -1),
            (-1,  0),          (1,  0),
            (-1,  1), (0,  1), (1,  1)
        ]

        mejor_x = enemigo2_x
        mejor_y = enemigo2_y
        mejor_distancia = abs(jugador2_x - enemigo2_x) + abs(jugador2_y - enemigo2_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo2_x + dx
            nuevo_y = enemigo2_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero2_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero2_tamano:
                continue

            if es_obstaculo2(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador2_x - nuevo_x) + abs(jugador2_y - nuevo_y)

            if nueva_distancia < mejor_distancia:

                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo2_x = mejor_x
        enemigo2_y = mejor_y


    def mover_jugador2(x, y):

        global jugador2_x
        global jugador2_y
        global enemigo2_x
        global enemigo2_y
        global turnos_jugador2

        if es_obstaculo2(x, y):
            return

        distancia_x = abs(x - jugador2_x)
        distancia_y = abs(y - jugador2_y)

        if distancia_x <= 1 and distancia_y <= 1:

            jugador2_x = x
            jugador2_y = y

            if jugador2_x == objetivo2_x and jugador2_y == objetivo2_y:

                renpy.hide_screen("tablero_minijuego2")
                renpy.show_screen("pantalla_victoria_minijuego2")
                return

            if es_zona_peligro2(jugador2_x, jugador2_y):

                renpy.hide_screen("tablero_minijuego2")
                renpy.show_screen("pantalla_derrota_minijuego2")
                return

            turnos_jugador2 += 1

            if turnos_jugador2 % 4 == 0:
                mover_enemigo_rey2()

            if jugador2_x == enemigo2_x and jugador2_y == enemigo2_y:

                renpy.hide_screen("tablero_minijuego2")
                renpy.show_screen("pantalla_derrota_minijuego2")
                return

            if es_zona_peligro2(jugador2_x, jugador2_y):

                renpy.hide_screen("tablero_minijuego2")
                renpy.show_screen("pantalla_derrota_minijuego2")
                return

            renpy.restart_interaction()


screen pantalla_victoria_minijuego2():

    modal True

    on "show" action [
        SetVariable("minijuego2_completado", True),
        SetVariable("equipo_desbloqueado", True)
    ]

    add "VictoriaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_victoria_minijuego2"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]


screen pantalla_derrota_minijuego2():

    modal True

    add "DerrotaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_derrota_minijuego2"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]