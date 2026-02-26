# Ejercicio 5: Condicionales anidados (Clima)

lluvia = False
sombrilla = True
bajo_techo = False

if lluvia:
    print("Está lloviendo ☔")

    if sombrilla or bajo_techo:
        print("Estás protegido de la lluvia 👍")

        if sombrilla and not bajo_techo:
            print("Usas sombrilla")
        elif bajo_techo and not sombrilla:
            print("Estás bajo techo")
    else:
        print("No tienes protección, te mojarás 😥")

else:
    print("No está lloviendo, no necesitas protección 😄")