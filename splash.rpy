
image logoN1:
    Transform("logo1.png", zoom=0.5)

image logoN2:
    Transform("logo2.png", zoom=0.5)

label splashscreen:

    scene black
    with fade

    show logoN1 at truecenter
    with dissolve
    pause 1

    hide logoN1
    with dissolve
    pause 1

    show logoN2 at truecenter
    with dissolve
    pause 1

    hide logoN2
    with dissolve
    pause 1

    #show expression Transform("logo2.png", zoom=0.3) at truecenter
    #with fade