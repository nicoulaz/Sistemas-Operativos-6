while True:
    print("--- MENÚ DE OPCIONES ---")
    print("1. Ver perfil")
    print("2. Cambiar ajustes")
    print("3. Salir")
    
    opcion = int(input("Elegí una opción: "))
    
    if opcion == 1:
        print("Abriendo perfil...")
    elif opcion == 2:
        print("Abriendo ajustes...")
    elif opcion == 3:
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida, poné otra")