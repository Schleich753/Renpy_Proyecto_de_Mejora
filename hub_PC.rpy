screen PantallaPC():

    modal True

    add "FondoPC.png"

    imagebutton:
        idle "empresa_bt.png"
        hover "empresa_bt_select.png"
        xpos 150
        ypos 120
        focus_mask True

        if minijuego1_completado or liberacion_datos:
           action[
                Play("sound", "audio/beep.ogg"),
                Show("info_empresa")
           ]
        else:
            
            action[
                Play("sound", "audio/error.ogg"),
                Show("info_bloqueada")
            ]

    imagebutton:
        idle "redes_bt.png"
        hover "redes_bt_select.png"
        xpos 150
        ypos 500
        focus_mask True

        if minijuego6_completado or liberacion_datos:
            
            action[
                Play("sound", "audio/beep.ogg"),
                Show("info_redes")
            ]
        else:
            action[
                Show("info_bloqueada"),
                Play("sound", "audio/error.ogg")
            ]

    imagebutton:
        idle "ubicacion_bt.png"
        hover "ubicacion_bt_select.png"
        xpos 570
        ypos 120
        focus_mask True

        if minijuego3_completado or liberacion_datos:
            action[
                Play("sound", "audio/beep.ogg"),
                Show("info_ubicacion")
            ]
        else:
            action[
                Show("info_bloqueada"),
                Play("sound", "audio/error.ogg")
            ]

    imagebutton:
        idle "contacto_bt.png"
        hover "contacto_bt_select.png"
        xpos 570
        ypos 500
        focus_mask True

        if minijuego5_completado or liberacion_datos:
            action[
                Play("sound", "audio/beep.ogg"),
                Show("info_contacto")
            ]
        else:
            action[
                Show("info_bloqueada"),
                Play("sound", "audio/error.ogg")
            ]


    imagebutton:
        idle "servicios_bt.png"
        hover "servicios_bt_select.png"
        xpos 1000
        ypos 500
        focus_mask True

        if minijuego4_completado or liberacion_datos:
            action[
                Play("sound", "audio/beep.ogg"), 
                Show("info_servicios")
            ]
        else:
            action[
                Show("info_bloqueada"),
                Play("sound", "audio/error.ogg")
            ]

    imagebutton:
        idle "equipo_bt.png"
        hover "equipo_bt_select.png"
        xpos 1000
        ypos 120
        focus_mask True

        if minijuego2_completado or liberacion_datos:
            action[
                Play("sound", "audio/beep.ogg"),
                Show("info_equipo")
            ]
        else:
            action[
                Show("info_bloqueada"),
                Play("sound", "audio/error.ogg")
            ]


    imagebutton:
        idle "min_bt.png"
        hover "min_bt_s.png"
        xpos 1450
        ypos 100
        focus_mask True
        action[
            Play("sound", "audio/beep.ogg"), 
            Show("PantallaMinijuegos")
        ]

    imagebutton:
        idle "SalirPC.png"
        hover "SalirPC_select.png"

        xpos 100
        ypos 900

        focus_mask True

        action [
            Play("sound", "audio/beep.ogg"), 
            Hide("PantallaPC"),
            Show("oficina")
        ]
      

    imagebutton:
        idle "liberar_bt.png"
        hover "liberar_bt_select.png"

        xpos 1550
        ypos 815

        focus_mask True

        action[
            Play("sound", "audio/beep.ogg"), 
            Show("confirmar_liberacion")
        ]


screen info_bloqueada():

    modal True

    add "InfoBloqueada.png"

    button:
        xsize 1920
        ysize 1080
        background None
        action Hide("info_bloqueada")


screen info_empresa():

    modal True

    add "InfoEmpresa.png"

    button:
        xsize 1920
        ysize 1080
        background None
        action Hide("info_empresa")


screen info_equipo():

    modal True

    add "InfoEquipo.png"

    button:
        xsize 1920
        ysize 1080
        background None
        action Hide("info_equipo")


screen info_ubicacion():

    modal True

    add "InfoUbicacion.png"

    button:
        xsize 1920
        ysize 1080
        background None
        action Hide("info_ubicacion")


screen info_servicios():

    modal True

    add "InfoServicios.png"

    button:
        xsize 1920
        ysize 1080
        background None
        action Hide("info_servicios")


screen info_contacto():

    modal True

    add "InfoContacto.png"

    button:
        xsize 1920
        ysize 1080
        background None
        action Hide("info_contacto")


screen info_redes():

    modal True

    add "InfoRedes.png"

    button:
        xsize 1920
        ysize 1080
        background None
        action Hide("info_redes")



screen confirmar_liberacion():

    modal True

    add "AlertaLiberacion.png"

    imagebutton:
        idle "Aceptar.png"
        hover "AceptarS.png"

        xpos 100
        ypos 225

        focus_mask True

        action [
            SetVariable("liberacion_datos", True),

            SetVariable("minijuego1_completado", False),
            SetVariable("minijuego2_completado", False),
            SetVariable("minijuego3_completado", False),
            SetVariable("minijuego4_completado", False),
            SetVariable("minijuego5_completado", False),
            SetVariable("minijuego6_completado", False),

            Hide("confirmar_liberacion"),
            Play("sound", "audio/beep.ogg")
        ]

    imagebutton:
        idle "Rechazar.png"
        hover "RechazarS.png"

        xpos 1360
        ypos 225

        focus_mask True

        action[
            Hide("confirmar_liberacion"),
            Play("sound", "audio/beep.ogg")
        ]