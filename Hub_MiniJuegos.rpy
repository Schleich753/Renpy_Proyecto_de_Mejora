screen PantallaMinijuegos():

    modal True

    add "FondoPC.png"

    imagebutton:

        idle "Level1.png"
        hover "Level1S.png"

        xpos 150
        ypos 100

        focus_mask True
        
        action [
            Play("sound", "audio/beep.ogg"), 
            Hide("PantallaMinijuegos"),
            Hide("PantallaPC"),
            Call("minijuego_tablero")
        ]

    imagebutton:

        idle "Level2.png"
        hover "Level2S.png"

        xpos 570
        ypos 100

        focus_mask True
        action [
            Play("sound", "audio/beep.ogg"), 
            Hide("PantallaMinijuegos"),
            Hide("PantallaPC"),
            Call("minijuego2_tablero")
        ]

    imagebutton:

        idle "Level3.png"
        hover "Level3S.png"

        xpos 990
        ypos 100

        focus_mask True
        action [
            Play("sound", "audio/beep.ogg"), 
            Hide("PantallaMinijuegos"),
            Hide("PantallaPC"),
            Call("minijuego3_tablero")
        ]

    imagebutton:

        idle "Level4.png"
        hover "Level4S.png"

        xpos 150
        ypos 550

        focus_mask True
        action [
            Play("sound", "audio/beep.ogg"), 
            Hide("PantallaMinijuegos"),
            Hide("PantallaPC"),
            Call("minijuego4_tablero")
        ]

    imagebutton:

        idle "Level5.png"
        hover "Level5S.png"

        xpos 570
        ypos 550

        focus_mask True
        action [
            Play("sound", "audio/beep.ogg"), 
            Hide("PantallaMinijuegos"),
            Hide("PantallaPC"),
            Call("minijuego5_tablero")
        ]

    imagebutton:

        idle "Level6.png"
        hover "Level6S.png"

        xpos 990
        ypos 550

        focus_mask True
        action [
            Play("sound", "audio/beep.ogg"), 
            Hide("PantallaMinijuegos"),
            Hide("PantallaPC"),
            Call("minijuego6_tablero")
        ]   

    imagebutton:

        idle "Atras.png"
        hover "AtrasS.png"

        xpos 1500
        ypos 100

        focus_mask True
        action[
            Play("sound", "audio/beep.ogg"),    
            Hide("PantallaMinijuegos")
        ]
    
    add "AyudaMinijuegos.png":
        xpos 1450
        ypos 260

    imagebutton:

        idle "boton_recompensa.png"
        hover "boton_recompensa_select.png"

        xpos 1370
        ypos 800

        focus_mask True

        action Function(comprobar_niveles_completos)



screen recompensa_final():

    modal True

    add "RecompensaFinal.png"

    button:

        xsize 1920
        ysize 1080

        background None

        action Hide("recompensa_final")