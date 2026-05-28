print("=============================================")
print("  SISTEMA PROFESIONAL DE COTIZACIÓN - TPG    ")
print("=============================================\n")

# Control del bucle principal
sistema_activo = True

while sistema_activo:
    # 1. Mostrar menú de opciones usando la lógica del viernes
    print("\n--- MENÚ DE SERVICIOS DISPONIBLES ---")
    print("1. Lavado Premium Int/Ext ($40)")
    print("2. Corrección de Pintura + Pulido ($150)")
    print("3. Tratamiento Cerámico Elite ($350)")
    print("4. Salir del Sistema")
    print("-------------------------------------")
    
    opcion = input("Selecciona una opción (1-4): ")
    
    # Inicializamos las variables del servicio actual
    servicio = ""
    precio_base = 0
    
    # 2. Lógica del Jueves (Condicionales para elegir el servicio)
    if opcion == "1":
        servicio = "Lavado Premium"
        precio_base = 40
    elif opcion == "2":
        servicio = "Corrección de Pintura"
        precio_base = 150
    elif opcion == "3":
        servicio = "Tratamiento Cerámico"
        precio_base = 350
    elif opcion == "4":
        print("\nCerrando caja y sistema. ¡Excelente jornada laboral!")
        sistema_activo = False
        continue # Rompe el bucle y va al final
    else:
        print("❌ Opción inválida. Intenta de nuevo.")
        continue # Reinicia el menú sin romper el programa

    # 3. Recolección de datos en vivo (Miércoles)
    print(f"\n-> Has seleccionado: {servicio}")
    cliente = input("Nombre del cliente: ")
    marca_vehiculo = input("Marca/Modelo del vehículo: ")
    es_grande = input("¿El vehículo es grande? (SUV / Camioneta) [si / no]: ")
    
    # 4. Cálculo inteligente de recargos
    recargo_tamano = 0
    if es_grande.lower() == "si":
        recargo_tamano = 30
        print("⚡ Se aplicó un recargo automático de $30 USD por dimensiones del vehículo.")
        
    total_neto = precio_base + recargo_tamano
    
    # 5. Despliegue del Recibo Final Profesional
    print("\n=========================================")
    print("            RECIBO DE COTIZACIÓN         ")
    print("=========================================")
    print(f" CLIENTE:  {cliente.upper()}")
    print(f" VEHÍCULO: {marca_vehiculo.upper()}")
    print(f" TRABAJO:  {servicio}")
    print(f" PRECIO BASE:  ${precio_base} USD")
    print(f" RECARGO SUV:  ${recargo_tamano} USD")
    print("-----------------------------------------")
    print(f" TOTAL NETO A COBRAR: ${total_neto} USD")
    print("=========================================")
    input("\nPresiona ENTER para volver al menú principal...")
