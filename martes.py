# 1. String (Texto - Siempre entre comillas)
nombre_cliente = "Lucas"
servicio_solicitado = "Pulido de Pintura"

# 2. Integer (Número entero - Sin comillas)
precio_base = 10000
recargo_suv = 3000

# 3. Float (Número con decimales)
impuesto = 16.50

# 4. Boolean (Verdadero o Falso - Primera letra en Mayúscula)
pago_realizado = True

# --- OPERACIONES CON VARIABLES ---
# Calculamos el subtotal sumando el precio base y el recargo
subtotal = precio_base + recargo_suv

# --- MOSTRAR RESULTADOS (Output) ---
print("----- RESUMEN DEL MARTES -----")
print(f"Cliente: {nombre_cliente}")
print(f"Servicio: {servicio_solicitado}")
print(f"Subtotal a cobrar: ${subtotal} USD")
print(f"¿El cliente ya pagó?: {pago_realizado}")
