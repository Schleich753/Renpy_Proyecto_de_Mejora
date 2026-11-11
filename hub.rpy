init python:
    import random

screen oficina():

    add "Oficina.png"
    on "show" action Play("music", "audio/Fondo_Oficina.ogg", loop=True)


    imagebutton:

        idle "Puerta.png"
        hover "Puerta_Selec.png"

        xpos 0
        ypos 0

        focus_mask True

        action[
        Play("sound", "audio/door.ogg"),
        ShowMenu("game_menu", title="Pausa")
        ]

    imagebutton:

        idle "Estante.png"
        hover "Estante_Selec.png"

        xpos 1510
        ypos 1

        focus_mask True

        action[
        Play("sound", "audio/estante.ogg"),
        Show("info_estante")
        ]

    imagebutton:

        idle "PC.png"
        hover "PC_Selec.png"

        xpos 700
        ypos 430

        focus_mask True

        action[
            Play("sound", "audio/PC_start.ogg"),    
            Show("PantallaPC")
        ]



screen info_estante():

    modal True

    button:

        xsize 1920
        ysize 1080

        action[
            Hide("info_estante")
        ]

    add "InfoEstante.png":
        xalign 0.5
        yalign 0.5