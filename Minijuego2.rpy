
default tablero_tamano = 8
default casilla_size = 128

default jugador_x = 3
default jugador_y = 3

default objetivo_x = 7
default objetivo_y = 7

default enemigo_x = 5
default enemigo_y = 5

default turnos_jugador = 0



label minijuego_tablero:

    $ jugador_x = 3
    $ jugador_y = 3

    $ enemigo_x = 5
    $ enemigo_y = 5

    $ turnos_jugador = 0

    call screen tablero_minijuego

    return



screen tablero_minijuego():

    modal True

    add Solid("#101010")

    fixed:

        xpos 448
        ypos 28

        for y in range(tablero_tamano):

            for x in range(tablero_tamano):

                add Transform("images/tablero/casilla.png", xysize=(casilla_size, casilla_size)):
                    xpos x * casilla_size
                    ypos y * casilla_size


        for y in range(tablero_tamano):

            for x in range(tablero_tamano):

                if es_movimiento_valido_jugador(x, y):

                    add Transform("images/tablero/Casilla_Moverse.png", xysize=(casilla_size, casilla_size)):
                        xpos x * casilla_size
                        ypos y * casilla_size


        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla_size, casilla_size)):
            xpos enemigo_x * casilla_size
            ypos enemigo_y * casilla_size


        add Transform("images/tablero/Casilla_Jugador.png", xysize=(casilla_size, casilla_size)):
            xpos jugador_x * casilla_size
            ypos jugador_y * casilla_size


        for y in range(tablero_tamano):

            for x in range(tablero_tamano):

                if es_zona_peligro(x, y):

                    add Transform("images/tablero/Casilla_Peligro.png", xysize=(casilla_size, casilla_size)):
                        xpos x * casilla_size
                        ypos y * casilla_size


        add Transform("images/tablero/Casilla_Objetivo.png", xysize=(casilla_size, casilla_size)):
            xpos objetivo_x * casilla_size
            ypos objetivo_y * casilla_size


        for y in range(tablero_tamano):

            for x in range(tablero_tamano):

                button:
                    xpos x * casilla_size
                    ypos y * casilla_size
                    xsize casilla_size
                    ysize casilla_size
                    background None

                    action Function(mover_jugador, x, y)



init python:

    def es_movimiento_valido_jugador(x, y):

        return abs(x - jugador_x) <= 1 and abs(y - jugador_y) <= 1 and not (x == jugador_x and y == jugador_y)


    def es_zona_peligro(x, y):

        return abs(x - enemigo_x) <= 1 and abs(y - enemigo_y) <= 1 and not (x == enemigo_x and y == enemigo_y)


    def mover_enemigo_rey():

        global enemigo_x
        global enemigo_y
        global jugador_x
        global jugador_y

        dx = 0
        dy = 0

        if jugador_x > enemigo_x:
            dx = 1
        elif jugador_x < enemigo_x:
            dx = -1

        if jugador_y > enemigo_y:
            dy = 1
        elif jugador_y < enemigo_y:
            dy = -1

        enemigo_x += dx
        enemigo_y += dy


    def mover_jugador(x, y):

        global jugador_x
        global jugador_y
        global enemigo_x
        global enemigo_y
        global turnos_jugador

        distancia_x = abs(x - jugador_x)
        distancia_y = abs(y - jugador_y)

        if distancia_x <= 1 and distancia_y <= 1:

            jugador_x = x
            jugador_y = y

            if jugador_x == objetivo_x and jugador_y == objetivo_y:

                renpy.hide_screen("tablero_minijuego")
                renpy.show_screen("pantalla_victoria_tablero")
                return

            if es_zona_peligro(jugador_x, jugador_y):

                renpy.hide_screen("tablero_minijuego")
                renpy.show_screen("pantalla_derrota_tablero")
                return

            turnos_jugador += 1

            if turnos_jugador % 5 == 0:
                mover_enemigo_rey()

            if jugador_x == enemigo_x and jugador_y == enemigo_y:

                renpy.hide_screen("tablero_minijuego")
                renpy.show_screen("pantalla_derrota_tablero")
                return

            if es_zona_peligro(jugador_x, jugador_y):

                renpy.hide_screen("tablero_minijuego")
                renpy.show_screen("pantalla_derrota_tablero")
                return

            renpy.restart_interaction()

screen pantalla_victoria_tablero():

    modal True

    on "show" action [
        SetVariable("minijuego1_completado", True),
        SetVariable("empresa_desbloqueada", True)
    ]

    add "VictoriaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_victoria_tablero"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]

screen pantalla_derrota_tablero():

    modal True

    add "DerrotaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_derrota_tablero"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]