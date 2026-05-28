print("--- BIENVENIDO AL SISTEMA DE DETAILING (MIÉRCOLES) ---")

# 1. Pedimos los datos en vivo usando input()
nombre_cliente = input("Escribe el nombre del cliente: ")
servicio_solicitado = input("¿Qué servicio se le va a realizar?: ")

# 2. Pedimos los precios
# ⚠️ IMPORTANTE: Todo lo que entra por input() es TEXTO. 
# Para poder hacer matemáticas, debemos envolverlo en int() para convertirlo a número entero.
precio_base = int(input("Ingresa el precio base del servicio ($): "))
recargo_suv = int(input("Ingresa el recargo por ser auto grande ($): "))

# 3. Hacemos la matemática
subtotal = precio_base + recargo_suv

# 4. Mostramos el resultado final en pantalla
print("\n----- RESUMEN GENERADO EN VIVO -----")
print(f"Cliente: {nombre_cliente}")
print(f"Servicio asignado: {servicio_solicitado}")
print(f"Total calculado: ${subtotal} USD")
