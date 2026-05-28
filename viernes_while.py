print("--- SISTEMA DE COTIZACIÓN CONTINUO (WHILE) ---")

# Creamos una variable que controla si el programa sigue corriendo
programa_activo = True

# El bucle se ejecutará indefinidamente mientras 'programa_activo' sea True
while programa_activo:
    print("\n[ Nueva Cotización Iniciada ]")
    
    # Simulamos una cotización rápida
    nombre = input("Nombre del cliente (o escribe 'salir' para terminar): ")
    
    # Verificamos si el usuario quiere cerrar el programa
    if nombre.lower() == "salir":
        print("\nCerrando el sistema... ¡Buen trabajo hoy!")
        programa_activo = False  # Al volverse False, el bucle 'while' se rompe solo
    else:
        servicio = input("¿Qué servicio desea?: ")
        precio = input("Precio base ($): ")
        
        print(f"\n-> Cotización guardada para {nombre}: {servicio} por ${precio} USD.")
        print("========================================")
