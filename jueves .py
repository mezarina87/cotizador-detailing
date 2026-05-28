print("--- COTIZADOR INTELIGENTE DE DETAILING (JUEVES) ---")

# 1. Recolección de datos básicos
nombre_cliente = input("Nombre del cliente: ")
servicio_solicitado = input("¿Qué servicio desea? (Lavado / Pulido / Cerámico): ")
precio_base = int(input("Introduce el precio base del servicio ($): "))

# 2. LA LÓGICA DEL JUEVES: Tomando decisiones
# Inicializamos el recargo en 0
recargo_suv = 0

# Le preguntamos al usuario por el tamaño del vehículo
es_grande = input("¿El vehículo es grande? (SUV / Camioneta) [si / no]: ")

# Evaluamos la respuesta (usamos .lower() para que funcione si escriben SI, Si o si)
if es_grande.lower() == "si":
    recargo_suv = 30
    print("-> ¡Alerta de sistema! Se aplicó un recargo automático de $30 por tamaño.")
else:
    print("-> Sin recargo por tamaño (Vehículo compacto).")

# 3. Cálculo del Total General
total_final = precio_base + recargo_suv

# 4. Recibo Final estructurado
print("\n========================================")
print(f"RESUMEN PARA: {nombre_cliente}")
print(f"Servicio: {servicio_solicitado}")
print(f"Recargo aplicado por tamaño: ${recargo_suv} USD")
print(f"TOTAL NETO A PAGAR: ${total_final} USD")
print("========================================")
