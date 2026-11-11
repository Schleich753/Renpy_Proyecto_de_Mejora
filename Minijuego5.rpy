
default tablero4_tamano = 11
default casilla4_size = 90

default jugador4_x = 0
default jugador4_y = 10

default objetivo4_x = 10
default objetivo4_y = 0

default enemigo4_x = 5
default enemigo4_y = 5

default enemigo4b_x = 7
default enemigo4b_y = 6

default turnos_jugador4 = 0

default obstaculos4 = [
    (0,8), (1,8), (3,8), (4,8), (5,8),
    (0,7), (1,7), (2,7), (5,7), (6,7), (7,7),
    (1,6), (2,6), (3,6), (8,6), (9,6),
    (0,4), (1,4), (2,4), (3,4), (7,4), (8,4),
    (2,2), (3,2), (4,2), (5,2), (8,2),
    (5,1), (6,1), (7,1),
    (9,3), (4,5), (6,5)
]


label minijuego4_tablero:

    $ jugador4_x = 0
    $ jugador4_y = 10

    $ enemigo4_x = 5
    $ enemigo4_y = 5

    $ enemigo4b_x = 7
    $ enemigo4b_y = 6

    $ turnos_jugador4 = 0

    call screen tablero_minijuego4

    return


screen tablero_minijuego4():

    modal True

    add Solid("#101010")

    fixed:

        xpos 465
        ypos 45

        for y in range(tablero4_tamano):
            for x in range(tablero4_tamano):

                add Transform("images/tablero/casilla.png", xysize=(casilla4_size, casilla4_size)):
                    xpos x * casilla4_size
                    ypos y * casilla4_size

        for y in range(tablero4_tamano):
            for x in range(tablero4_tamano):

                if es_obstaculo4(x, y):

                    add Transform("images/tablero/Casilla_Obstaculo.png", xysize=(casilla4_size, casilla4_size)):
                        xpos x * casilla4_size
                        ypos y * casilla4_size

        for y in range(tablero4_tamano):
            for x in range(tablero4_tamano):

                if es_movimiento_valido_jugador4(x, y):

                    add Transform("images/tablero/Casilla_Moverse.png", xysize=(casilla4_size, casilla4_size)):
                        xpos x * casilla4_size
                        ypos y * casilla4_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla4_size, casilla4_size)):
            xpos enemigo4_x * casilla4_size
            ypos enemigo4_y * casilla4_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla4_size, casilla4_size)):
            xpos enemigo4b_x * casilla4_size
            ypos enemigo4b_y * casilla4_size

        add Transform("images/tablero/Casilla_Jugador.png", xysize=(casilla4_size, casilla4_size)):
            xpos jugador4_x * casilla4_size
            ypos jugador4_y * casilla4_size

        for y in range(tablero4_tamano):
            for x in range(tablero4_tamano):

                if es_zona_peligro4(x, y):

                    add Transform("images/tablero/Casilla_Peligro.png", xysize=(casilla4_size, casilla4_size)):
                        xpos x * casilla4_size
                        ypos y * casilla4_size

        add Transform("images/tablero/Casilla_Objetivo.png", xysize=(casilla4_size, casilla4_size)):
            xpos objetivo4_x * casilla4_size
            ypos objetivo4_y * casilla4_size

        for y in range(tablero4_tamano):
            for x in range(tablero4_tamano):

                button:
                    xpos x * casilla4_size
                    ypos y * casilla4_size
                    xsize casilla4_size
                    ysize casilla4_size
                    background None

                    action Function(mover_jugador4, x, y)


init python:

    def es_obstaculo4(x, y):
        return (x, y) in obstaculos4


    def es_movimiento_valido_jugador4(x, y):

        return (
            abs(x - jugador4_x) <= 1
            and abs(y - jugador4_y) <= 1
            and not (x == jugador4_x and y == jugador4_y)
            and not es_obstaculo4(x, y)
        )


    def es_zona_peligro4(x, y):

        peligro_enemigo_rey = (
            abs(x - enemigo4_x) <= 1
            and abs(y - enemigo4_y) <= 1
            and not (x == enemigo4_x and y == enemigo4_y)
        )

        peligro_enemigo_recto = (
            abs(x - enemigo4b_x) + abs(y - enemigo4b_y) == 1
        )

        return (
            (peligro_enemigo_rey or peligro_enemigo_recto)
            and not es_obstaculo4(x, y)
        )


    def mover_enemigo_rey4():

        global enemigo4_x
        global enemigo4_y

        movimientos = [
            (-1, -1), (0, -1), (1, -1),
            (-1,  0),          (1,  0),
            (-1,  1), (0,  1), (1,  1)
        ]

        mejor_x = enemigo4_x
        mejor_y = enemigo4_y
        mejor_distancia = abs(jugador4_x - enemigo4_x) + abs(jugador4_y - enemigo4_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo4_x + dx
            nuevo_y = enemigo4_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero4_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero4_tamano:
                continue

            if es_obstaculo4(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador4_x - nuevo_x) + abs(jugador4_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo4_x = mejor_x
        enemigo4_y = mejor_y


    def mover_enemigo_recto4():

        global enemigo4b_x
        global enemigo4b_y

        movimientos = [
            (0, -1),
            (-1, 0),
            (1, 0),
            (0, 1)
        ]

        mejor_x = enemigo4b_x
        mejor_y = enemigo4b_y
        mejor_distancia = abs(jugador4_x - enemigo4b_x) + abs(jugador4_y - enemigo4b_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo4b_x + dx
            nuevo_y = enemigo4b_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero4_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero4_tamano:
                continue

            if es_obstaculo4(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador4_x - nuevo_x) + abs(jugador4_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo4b_x = mejor_x
        enemigo4b_y = mejor_y


    def mover_jugador4(x, y):

        global jugador4_x
        global jugador4_y
        global turnos_jugador4

        if es_obstaculo4(x, y):
            return

        distancia_x = abs(x - jugador4_x)
        distancia_y = abs(y - jugador4_y)

        if distancia_x <= 1 and distancia_y <= 1:

            jugador4_x = x
            jugador4_y = y

            if jugador4_x == objetivo4_x and jugador4_y == objetivo4_y:

                renpy.hide_screen("tablero_minijuego4")
                renpy.show_screen("pantalla_victoria_minijuego4")
                return

            if es_zona_peligro4(jugador4_x, jugador4_y):

                renpy.hide_screen("tablero_minijuego4")
                renpy.show_screen("pantalla_derrota_minijuego4")
                return

            turnos_jugador4 += 1

            if turnos_jugador4 % 3 == 0:
                mover_enemigo_rey4()

            if turnos_jugador4 % 2 == 0:
                mover_enemigo_recto4()

            if jugador4_x == enemigo4_x and jugador4_y == enemigo4_y:

                renpy.hide_screen("tablero_minijuego4")
                renpy.show_screen("pantalla_derrota_minijuego4")
                return

            if jugador4_x == enemigo4b_x and jugador4_y == enemigo4b_y:

                renpy.hide_screen("tablero_minijuego4")
                renpy.show_screen("pantalla_derrota_minijuego4")
                return

            if es_zona_peligro4(jugador4_x, jugador4_y):

                renpy.hide_screen("tablero_minijuego4")
                renpy.show_screen("pantalla_derrota_minijuego4")
                return

            renpy.restart_interaction()


screen pantalla_victoria_minijuego4():

    modal True

    on "show" action [
        SetVariable("minijuego4_completado", True),
        SetVariable("servicios_desbloqueados", True)
    ]

    add "VictoriaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_victoria_minijuego4"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]


screen pantalla_derrota_minijuego4():

    modal True

    add "DerrotaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_derrota_minijuego4"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]