# Ejercicio 3: Sistema de seguridad para encendido de automóvil
# Simula las condiciones para que un auto pueda moverse

# Paso 1: Definir estado actual del vehículo
gasolina = 10          # Litros en el tanque
temperatura = 10       # Grados Celsius del motor

# Paso 2: Definir límites de seguridad
min_gasolina = 5       # Mínimo de gasolina requerido
max_temperatura = 45   # Temperatura máxima segura

# Paso 3: Verificar condiciones
print("=== SISTEMA DE DIAGNÓSTICO DEL VEHÍCULO ===")
print(f"🔋 Gasolina actual: {gasolina} litros")
print(f"🌡️  Temperatura motor: {temperatura}°C")
print(f"\n--- Límites de seguridad ---")
print(f"⛽ Mínimo de gasolina: {min_gasolina} litros")
print(f"🔥 Temperatura máxima: {max_temperatura}°C")

# Paso 4: Evaluar con operador AND
if gasolina > min_gasolina and temperatura < max_temperatura:
    movimiento = True
    print("\n✅ VEHÍCULO LISTO PARA MOVERSE")
    print("🚗 Todas las condiciones de seguridad cumplidas")
else:
    movimiento = False
    print("\n⛔ VEHÍCULO NO PUEDE MOVERSE")
    
    # Diagnóstico específico
    if gasolina <= min_gasolina:
        print("⚠️  Nivel de gasolina insuficiente")
    if temperatura >= max_temperatura:
        print("⚠️  Temperatura del motor muy alta")

# Paso 5: Estado final
print(f"\n🔧 Estado de movimiento: {movimiento}")