init python:

    def comprobar_niveles_completos():

        if (
            minijuego1_completado
            and minijuego2_completado
            and minijuego3_completado
            and minijuego4_completado
            and minijuego5_completado
            and minijuego6_completado
        ):
            renpy.sound.play("sound", "audio/beep.ogg"), 
            renpy.show_screen("recompensa_final")

        else:

            renpy.sound.play("audio/error.ogg")