print("--- SISTEMA DE CONTROL DE SERVICIOS (VIERNES) ---\n")

# 1. Creamos una LISTA de servicios (en Python van entre corchetes [] y separados por comas)
servicios_detailing = [
    "Lavado Premium", 
    "Pulido de Faros", 
    "Corrección de Pintura", 
    "Tratamiento Cerámico", 
    "Limpieza de Interiores"
]

print("Menú de Servicios Disponibles hoy:")
print("---------------------------------")

# 2. EL BUCLE FOR: Recorre la lista elemento por elemento
# "servicio" es una variable temporal que toma el valor de cada elemento en cada vuelta
for servicio in servicios_detailing:
    print(f"• Servicio: {servicio}")

print("---------------------------------")
print("¡Lista desplegada automáticamente usando un Bucle For!")
