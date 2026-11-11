init python:
    import random

default puntos = 0
default vidas = 3

default record_errores = 0

default palabras_codigo = [

    "<html>",
    "<body>",
    "<div>",
    "<style>",
    "<script>",
    "<header>",
    "<footer>",
    "<nav>",
    "<error>",
    "<bug>",
    "<fail>",
    "<broken>"

]

label minijuego_errores:

    $ puntos = 0
    $ vidas = 3

    call screen juego_errores

    return

screen juego_errores():

    modal True

    add "FondoPC.png"

    text "Puntos: [puntos]":
        xpos 50
        ypos 50
        size 40

    text "Vidas: [vidas]":
        xpos 50
        ypos 100
        size 40

    fixed:

        for i in range(12):

            $ palabra = random.choice(palabras_codigo)

            $ es_error = random.randint(1, 4) == 1

            if es_error:

                textbutton "[palabra]":

                    xpos random.randint(200, 1500)
                    ypos random.randint(200, 800)

                    text_color "#ff0000"

                    action [

                        SetVariable("puntos", puntos + 1),

                        If(
                            puntos + 1 > record_errores,
                            SetVariable("record_errores", puntos + 1)
                        ),

                        Function(renpy.restart_interaction)
                    ]

            else:

                textbutton "[palabra]":

                    xpos random.randint(200, 1500)
                    ypos random.randint(200, 800)

                    text_color "#ffffff"

                    action [

                        SetVariable("vidas", vidas - 1),

                        Function(renpy.restart_interaction)
                    ]

    if vidas <= 0:

        timer 0.1 action Return()