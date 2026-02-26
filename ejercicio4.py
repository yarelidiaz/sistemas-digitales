helado = True
dulce = False

# Paso 2: Función para dar recompensa
def dar_recompensa(tiene_helado, tiene_dulce):
    """Muestra qué recompensa recibe el niño"""

    if tiene_helado and not tiene_dulce:
        print("Recompensa: HELADO")

    elif tiene_dulce and not tiene_helado:
        print("Recompensa: DULCE")

    elif tiene_helado and tiene_dulce:
        print("ERROR: No puedes tener ambos")
    else:
        print("Sin recompensa")