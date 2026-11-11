# Personajes

define i = Character("???")

define A = Character("Almando")

image bg oficina = "Oficina.png"
image Almando1 = "Almando.png"
image Almando2= "Almando2.png"
image bg Pasillo = "Pasillo.png"

#juego

label start:
  
play music "audio/Fondo.ogg" loop
scene bg Pasillo

i "Que fría esta la noche. ¿No lo crees?"
i "Bienvenido, tú debes ser nuestro invitado especial"
show Almando1
A "Me presento, mi nombre es Almando"
A "Me alegra mucho que te hayas animado a dar un vistazo a nuestro edificio"
hide Almando1
show Almando2
A "Sin embargo, tengo un mejor plan para que tu estancia sea más entretenida, en vez de un simple recorrido"
hide Almando2
show Almando1
A "¿Estas listo para empezar?"
menu Eleccion1:
    "Si, estoy listo":
        jump Acepta
    "Necesito un poco de guía":
        jump NoAcepta

label Acepta:
    A "Excelente, no perdamos tiempo"
    
    A "La noche apenas empieza"

    A "Sígueme a tu oficina"

    jump Continue
    
label NoAcepta:
    A "Cuéntame, ¿Cuál es tu inquietud?"
    menu:
        "No conozco los controles...":
            jump Guia1
        "¿Que se supone que hare?":
            jump Guia2
        "Discúlpame, ya no es necesario":
            jump Omitir

label NoAcepta2:
    menu:
        "¿Puedes repetirme los controles, por favor?":
            jump Guia1
        "¿Que se supone que haga?":
            jump Guia2
        "No tengo más dudas":
            jump Omitir
    
label Guia1:
    A "Eso es bastante simple"
    A "Deberás usar tu mano dominante, o en otras palabras, deberás usar el ratón o mouse para poder interactuar con las cosas"
    A "Por lo que solo deberás de preocuparte en que harás clic, no hay mucho de qué preocuparse"

    A "¿Alguna duda más?"
    jump NoAcepta2

label Guia2:
    A "De eso no te preocupes aún, en tu oficina hablaremos de eso"
    A "¿Algo más?"
    jump NoAcepta2

label Omitir:
    A "Muy bien, no alarmes, si tienes más dudas ahora o a futuro tendras lo necesario en tu oficina"
    A "Ahora, sígueme"
    jump Continue

label Continue:
    scene bg oficina
 
    A "Esta es tú oficina, pero antes de dejarte empezar un turno, quiero saber algo, lo más importante y que no podemos pase por alto"

    $ player_name = renpy.input("Dime, ¿Cuál es tu nombre?")
    $ player_name = player_name.strip()
    if player_name == "":
        $ player_name = "Alex" 

    A "Un placer conocerte, [player_name]"

    show Almando1
    A "Seguro dudas en que haremos"
    A "Pero por un día trabajaras como si fueras parte de nuestro equipo, con tareas bastante sencillas"
    A "Yo trabajo, o mejor dicho, aquí trabajamos para la querida empresa Alma Quinta"
    hide Almando1
    show Almando2
    A "Yo soy solo uno de sus muchos agentes. quienes estamos entrenados para proteger y atender a nuestros clientes"
    A "En la estantería a tu derecha tendrás un poco de información básica sobre como interactuar con tu entorno en caso de que tengas dudas"
    A "Trabajamos más que nada, en el mundo digital, y para ello está la computadora en el escritorio"
    A "Tus tareas serán bastante simples, y estarás libre de explorarlas e incluso de cumplirlas, no te preocupes en fallar"
    A "Pero..."
    hide Almando2
    show Almando1
    A "Eso no significa que tu esfuerzo y tiempo será en vano"
    A "Si llegas a cumplir con todas las tareas serás recompensado"
    A "Usa la computadora del escritorio frente a ti"
    A "Si deseas salir y guardar tu progreso, interactúa con la puerta a tu izquierda"
    A "Mucha suerte, pero estoy seguro que no lo necesitaras"
    hide Almando1

    stop music

    call screen oficina()


return