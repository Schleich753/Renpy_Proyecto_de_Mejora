
default tablero5_tamano = 11
default casilla5_size = 90

default jugador5_x = 0
default jugador5_y = 10

default objetivo5_x = 10
default objetivo5_y = 0

default enemigo5_x = 5
default enemigo5_y = 5

default enemigo5b_x = 7
default enemigo5b_y = 6

default enemigo5c_x = 3
default enemigo5c_y = 3

default turnos_jugador5 = 0

default obstaculos5 = [

    (1,1), (2,1), (3,1), (7,1), (8,1), (9,1),
    (1,2), (5,2), (9,2),
    (1,3), (3,3), (4,3), (5,3), (7,3), (9,3),
    (3,4), (7,4),
    (1,5), (2,5), (3,5), (7,5), (8,5), (9,5),
    (3,6), (7,6),
    (1,7), (3,7), (5,7), (6,7), (7,7), (9,7),
    (1,8), (5,8), (9,8),
    (1,9), (2,9), (3,9), (7,9), (8,9), (9,9)
]


label minijuego5_tablero:

    $ jugador5_x = 0
    $ jugador5_y = 10

    $ enemigo5_x = 5
    $ enemigo5_y = 5

    $ enemigo5b_x = 7
    $ enemigo5b_y = 6

    $ enemigo5c_x = 3
    $ enemigo5c_y = 3

    $ turnos_jugador5 = 0

    call screen tablero_minijuego5

    return


screen tablero_minijuego5():

    modal True

    add Solid("#101010")

    fixed:

        xpos 465
        ypos 45

        for y in range(tablero5_tamano):
            for x in range(tablero5_tamano):

                add Transform("images/tablero/casilla.png", xysize=(casilla5_size, casilla5_size)):
                    xpos x * casilla5_size
                    ypos y * casilla5_size

        for y in range(tablero5_tamano):
            for x in range(tablero5_tamano):

                if es_obstaculo5(x, y):

                    add Transform("images/tablero/Casilla_Obstaculo.png", xysize=(casilla5_size, casilla5_size)):
                        xpos x * casilla5_size
                        ypos y * casilla5_size

        for y in range(tablero5_tamano):
            for x in range(tablero5_tamano):

                if es_movimiento_valido_jugador5(x, y):

                    add Transform("images/tablero/Casilla_Moverse.png", xysize=(casilla5_size, casilla5_size)):
                        xpos x * casilla5_size
                        ypos y * casilla5_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla5_size, casilla5_size)):
            xpos enemigo5_x * casilla5_size
            ypos enemigo5_y * casilla5_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla5_size, casilla5_size)):
            xpos enemigo5b_x * casilla5_size
            ypos enemigo5b_y * casilla5_size

        add Transform("images/tablero/Casilla_Enemigo.png", xysize=(casilla5_size, casilla5_size)):
            xpos enemigo5c_x * casilla5_size
            ypos enemigo5c_y * casilla5_size

        add Transform("images/tablero/Casilla_Jugador.png", xysize=(casilla5_size, casilla5_size)):
            xpos jugador5_x * casilla5_size
            ypos jugador5_y * casilla5_size

        for y in range(tablero5_tamano):
            for x in range(tablero5_tamano):

                if es_zona_peligro5(x, y):

                    add Transform("images/tablero/Casilla_Peligro.png", xysize=(casilla5_size, casilla5_size)):
                        xpos x * casilla5_size
                        ypos y * casilla5_size

        add Transform("images/tablero/Casilla_Objetivo.png", xysize=(casilla5_size, casilla5_size)):
            xpos objetivo5_x * casilla5_size
            ypos objetivo5_y * casilla5_size


        for y in range(tablero5_tamano):
            for x in range(tablero5_tamano):

                button:
                    xpos x * casilla5_size
                    ypos y * casilla5_size
                    xsize casilla5_size
                    ysize casilla5_size
                    background None

                    action Function(mover_jugador5, x, y)


init python:

    def es_obstaculo5(x, y):
        return (x, y) in obstaculos5


    def es_movimiento_valido_jugador5(x, y):

        return (
            abs(x - jugador5_x) <= 1
            and abs(y - jugador5_y) <= 1
            and not (x == jugador5_x and y == jugador5_y)
            and not es_obstaculo5(x, y)
        )


    def linea_libre_torre5(x, y):

        if x == enemigo5c_x:

            paso = 1 if y > enemigo5c_y else -1

            for yy in range(enemigo5c_y + paso, y, paso):
                if es_obstaculo5(x, yy):
                    return False

            return True

        if y == enemigo5c_y:

            paso = 1 if x > enemigo5c_x else -1

            for xx in range(enemigo5c_x + paso, x, paso):
                if es_obstaculo5(xx, y):
                    return False

            return True

        return False


    def es_zona_peligro5(x, y):

        peligro_rey = (
            abs(x - enemigo5_x) <= 1
            and abs(y - enemigo5_y) <= 1
            and not (x == enemigo5_x and y == enemigo5_y)
        )

        peligro_recto = (
            abs(x - enemigo5b_x) + abs(y - enemigo5b_y) == 1
        )

        peligro_torre = (
            (x == enemigo5c_x or y == enemigo5c_y)
            and not (x == enemigo5c_x and y == enemigo5c_y)
            and linea_libre_torre5(x, y)
        )

        return (
            (peligro_rey or peligro_recto or peligro_torre)
            and not es_obstaculo5(x, y)
        )


    def mover_enemigo_rey5():

        global enemigo5_x
        global enemigo5_y

        movimientos = [
            (-1, -1), (0, -1), (1, -1),
            (-1,  0),          (1,  0),
            (-1,  1), (0,  1), (1,  1)
        ]

        mejor_x = enemigo5_x
        mejor_y = enemigo5_y
        mejor_distancia = abs(jugador5_x - enemigo5_x) + abs(jugador5_y - enemigo5_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo5_x + dx
            nuevo_y = enemigo5_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero5_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero5_tamano:
                continue

            if es_obstaculo5(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador5_x - nuevo_x) + abs(jugador5_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo5_x = mejor_x
        enemigo5_y = mejor_y


    def mover_enemigo_recto5():

        global enemigo5b_x
        global enemigo5b_y

        movimientos = [
            (0, -1),
            (-1, 0),
            (1, 0),
            (0, 1)
        ]

        mejor_x = enemigo5b_x
        mejor_y = enemigo5b_y
        mejor_distancia = abs(jugador5_x - enemigo5b_x) + abs(jugador5_y - enemigo5b_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo5b_x + dx
            nuevo_y = enemigo5b_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero5_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero5_tamano:
                continue

            if es_obstaculo5(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador5_x - nuevo_x) + abs(jugador5_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo5b_x = mejor_x
        enemigo5b_y = mejor_y


    def mover_enemigo_torre5():

        global enemigo5c_x
        global enemigo5c_y

        movimientos = [
            (0, -1),
            (-1, 0),
            (1, 0),
            (0, 1)
        ]

        mejor_x = enemigo5c_x
        mejor_y = enemigo5c_y
        mejor_distancia = abs(jugador5_x - enemigo5c_x) + abs(jugador5_y - enemigo5c_y)

        for dx, dy in movimientos:

            nuevo_x = enemigo5c_x + dx
            nuevo_y = enemigo5c_y + dy

            if nuevo_x < 0 or nuevo_x >= tablero5_tamano:
                continue

            if nuevo_y < 0 or nuevo_y >= tablero5_tamano:
                continue

            if es_obstaculo5(nuevo_x, nuevo_y):
                continue

            nueva_distancia = abs(jugador5_x - nuevo_x) + abs(jugador5_y - nuevo_y)

            if nueva_distancia < mejor_distancia:
                mejor_distancia = nueva_distancia
                mejor_x = nuevo_x
                mejor_y = nuevo_y

        enemigo5c_x = mejor_x
        enemigo5c_y = mejor_y


    def mover_jugador5(x, y):

        global jugador5_x
        global jugador5_y
        global turnos_jugador5

        if es_obstaculo5(x, y):
            return

        distancia_x = abs(x - jugador5_x)
        distancia_y = abs(y - jugador5_y)

        if distancia_x <= 1 and distancia_y <= 1:

            jugador5_x = x
            jugador5_y = y

            if jugador5_x == objetivo5_x and jugador5_y == objetivo5_y:

                renpy.hide_screen("tablero_minijuego5")
                renpy.show_screen("pantalla_victoria_minijuego5")
                return

            if es_zona_peligro5(jugador5_x, jugador5_y):

                renpy.hide_screen("tablero_minijuego5")
                renpy.show_screen("pantalla_derrota_minijuego5")
                return

            turnos_jugador5 += 1

            if turnos_jugador5 % 2 == 0:
                mover_enemigo_rey5()

            if turnos_jugador5 % 1 == 0:
                mover_enemigo_recto5()

            if turnos_jugador5 % 2 == 0:
                mover_enemigo_torre5()

            if jugador5_x == enemigo5_x and jugador5_y == enemigo5_y:

                renpy.hide_screen("tablero_minijuego5")
                renpy.show_screen("pantalla_derrota_minijuego5")
                return

            if jugador5_x == enemigo5b_x and jugador5_y == enemigo5b_y:

                renpy.hide_screen("tablero_minijuego5")
                renpy.show_screen("pantalla_derrota_minijuego5")
                return

            if jugador5_x == enemigo5c_x and jugador5_y == enemigo5c_y:

                renpy.hide_screen("tablero_minijuego5")
                renpy.show_screen("pantalla_derrota_minijuego5")
                return

            if es_zona_peligro5(jugador5_x, jugador5_y):

                renpy.hide_screen("tablero_minijuego5")
                renpy.show_screen("pantalla_derrota_minijuego5")
                return

            renpy.restart_interaction()


screen pantalla_victoria_minijuego5():

    modal True

    on "show" action [
        SetVariable("minijuego5_completado", True),
        SetVariable("contacto_desbloqueado", True)
    ]

    add "VictoriaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_victoria_minijuego5"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]


screen pantalla_derrota_minijuego5():

    modal True

    add "DerrotaTablero.png"

    button:
        xsize 1920
        ysize 1080
        background None

        action [
            Hide("pantalla_derrota_minijuego5"),
            Show("PantallaPC"),
            Show("PantallaMinijuegos")
        ]