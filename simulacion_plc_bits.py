"""
Simulación de Ciclo de Scan de un PLC y Control de E/S mediante Máscaras de Bits
Autor: Estudiante de FP en Automatización y Robótica Industrial
Descripción: 
    Simula la lectura del byte de entradas digitales (IB0) y el control seguro 
    del byte de salidas (QB0) utilizando operadores a nivel de bits (&, |, ~, <<).
"""

# Estado inicial del byte de salidas (QB0):
# Supongamos que la cinta transportadora principal (Q0.0) ya está en marcha -> 00000001
QB0 = 0b00000001

# Definición de máscaras (cables físicos virtuales)
SETA_EMERGENCIA_I0_0 = 1 << 0  # Bit 0 (00000001 -> Decimal: 1)
SENSOR_PIEZA_I0_2    = 1 << 2  # Bit 2 (00000100 -> Decimal: 4)
PISTON_EXPULSOR_Q0_5 = 1 << 5  # Bit 5 (00100000 -> Decimal: 32)

print("=== INICIANDO SIMULACIÓN DE PLC ===")
print("Estado inicial de salidas (QB0):", format(QB0, "08b"), "(Cinta Q0.0 activa)\n")

# Bucle principal (imita el ciclo de Scan continuo del autómata)
while True:
    entrada = input("Ingresa byte de entradas IB0 en decimal (ej. 0=Reposo, 4=Pieza, 5=Pieza+Emergencia) o 'salir': ")
    
    if entrada.lower() == "salir":
        print("Deteniendo simulación del PLC...")
        break
    
    # Validamos que sea un número
    if not entrada.isdigit():
        print("Error: Por favor ingresa un número entero válido (0-255).")
        continue

    IB0 = int(entrada)
    print(f"Lectura física IB0: {format(IB0, '08b')} (Decimal: {IB0})")

    # 1. PRIORIDAD MÁXIMA: Seguridad (Seta de emergencia en I0.0)
    if IB0 & SETA_EMERGENCIA_I0_0:
        QB0 = QB0 & ~PISTON_EXPULSOR_Q0_5  # RESET seguro: corta el pistón sin apagar otros sistemas
        print("🚨 [EMERGENCIA] Seta I0.0 activada. Maniobra de pistón bloqueada por seguridad.")

    # 2. MANIOBRA AUTOMÁTICA: Detección de pieza en I0.2
    elif IB0 & SENSOR_PIEZA_I0_2:
        QB0 = QB0 | PISTON_EXPULSOR_Q0_5   # SET: Activa Q0.5 respetando el resto de salidas
        print("⚙️ [OPERACIÓN] Pieza detectada en I0.2 -> Pistón expulsor Q0.5 ACTIVADO.")

    # 3. ESTADO DE REPOSO: Sin emergencia ni pieza
    else:
        QB0 = QB0 & ~PISTON_EXPULSOR_Q0_5  # RESET: Retrae el pistón Q0.5
        print("⏳ [ESPERA] Sin pieza en sensor -> Pistón Q0.5 retraído.")

    print("Estado actual de salidas (QB0):", format(QB0, "08b"), "\n" + "-"*50)
