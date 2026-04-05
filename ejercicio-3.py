# Ejercicio 3: "Agenda de Turnos con Nombres (sin listas)"



lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4  = ""

martes1 = ""
martes2 = ""
martes3 = ""

# 1) Pedir nombre del operador
while True:
    print("-"*101)
    operador = input("\nIngrese el nombre del operador: ").strip()

    if not operador.isalpha() or operador == "":
        print("\nError: El nombre del operador solo puede contener letras y no puede estar vacío.\n")
        continue
    else:
        print(f"\n¡Bienvenido, {operador}!\n")
        break

# 2) Menú repetitivo hasta salir
while True:
    print("-"*101)
    print("1) Reservar turno -- 2) Cancelar turno -- 3) Ver agenda del día -- 4) Ver resumen general -- 5) Salir")
    print("-"*101)

    opcion_str = input("\nOpción (1-5): ").strip()

    if not opcion_str.isdigit():
        print("\nError: Ingrese un número válido.\n")
        continue

    opcion = int(opcion_str)

    if opcion < 1 or opcion > 5:
        print("\nError: Opción fuera de rango. Ingrese un número entre 1 y 5.\n")
        continue
    
    # 3) Reservar turno
    if opcion == 1:
        while True:
            print("\n----------------- Reservar turno -----------------\n")
            dia_str = input("Ingrese el día a reservar (Lunes=1, Martes=2): ").strip()
            if not dia_str.isdigit() or int(dia_str) < 1 or int(dia_str) > 2:
                print("\nError: Ingrese un número válido (1 o 2).")
                continue

            dia = int(dia_str)

            paciente = input("Ingrese el nombre del paciente: ").strip()
            if paciente == "" or not paciente.isalpha():
                print("\nError: El nombre del paciente solo puede contener letras y no puede estar vacío.\n")
                continue
            
            if dia == 1:
                if lunes1 == paciente or lunes2 == paciente or lunes3 == paciente or lunes4 == paciente:
                    print(f"\nError: El paciente '{paciente}' ya tiene un turno reservado el lunes.\n")
                    continue
                elif lunes1 == "":
                    lunes1 = paciente
                    print(f"\nTurno reservado para '{paciente}' el lunes.\n")
                elif lunes2 == "":
                    lunes2 = paciente
                    print(f"\nTurno reservado para '{paciente}' el lunes.\n")
                elif lunes3 == "":
                    lunes3 = paciente
                    print(f"\nTurno reservado para '{paciente}' el lunes.\n")
                elif lunes4 == "":
                    lunes4 = paciente
                    print(f"\nTurno reservado para '{paciente}' el lunes.\n")
                else:
                    print("\nNo hay turnos disponibles para el lunes.\n")
                
            else: # Martes
                if martes1 == paciente or martes2 == paciente or martes3 == paciente:
                    print(f"\nError: El paciente '{paciente}' ya tiene un turno reservado el martes.\n")
                    continue
                elif martes1 == "":
                    martes1 = paciente
                    print(f"\nTurno reservado para '{paciente}' el martes.\n")
                elif martes2 == "":
                    martes2 = paciente
                    print(f"\nTurno reservado para '{paciente}' el martes.\n")
                elif martes3 == "":
                    martes3 = paciente
                    print(f"\nTurno reservado para '{paciente}' el martes.\n")
                else:
                    print("\nNo hay turnos disponibles para el martes.\n")
            break
    
    # 4) Cancelar turno
    elif opcion == 2:
        while True:
            print("\n----------------- Cancelar turno -----------------\n")
            dia_str = input("Ingrese el día del turno a cancelar (Lunes=1, Martes=2): ").strip()
            if not dia_str.isdigit() or int(dia_str) < 1 or int(dia_str) > 2:
                print("\nError: Ingrese un número válido (1 o 2).\n")
                continue

            dia = int(dia_str)

            paciente = input("Ingrese el nombre del paciente: ").strip()
            if paciente == "" or not paciente.isalpha():
                print("\nError: El nombre del paciente solo puede contener letras y no puede estar vacío.\n")
                continue

            if dia == 1:
                if paciente == lunes1:
                    lunes1 = ""
                    print(f"\nTurno de '{paciente}' cancelado el lunes.\n")
                elif paciente == lunes2:
                    lunes2 = ""
                    print(f"\nTurno de '{paciente}' cancelado el lunes.\n")
                elif paciente == lunes3:
                    lunes3 = ""
                    print(f"\nTurno de '{paciente}' cancelado el lunes.\n")
                elif paciente == lunes4:
                    lunes4 = ""
                    print(f"\nTurno de '{paciente}' cancelado el lunes.\n")
                else:
                    print(f"\nNo se encontró un turno para '{paciente}' el lunes.\n")
        
            else: # Martes
                if paciente == martes1:
                    martes1 = ""
                    print(f"\nTurno de '{paciente}' cancelado el martes.\n")
                elif paciente == martes2:
                    martes2 = ""
                    print(f"\nTurno de '{paciente}' cancelado el martes.\n")
                elif paciente == martes3:
                    martes3 = ""
                    print(f"\nTurno de '{paciente}' cancelado el martes.\n")
                else:
                    print(f"\nNo se encontró un turno para '{paciente}' el martes.\n")
            break
    
    # 5) Ver agenda del día
    elif opcion == 3:
        print("\n----------------- Agenda del día -----------------\n")
        print("Lunes:")
        print(f"  Turno 1: {lunes1 if lunes1 != '' else '(Libre)'}")
        print(f"  Turno 2: {lunes2 if lunes2 != '' else '(Libre)'}")
        print(f"  Turno 3: {lunes3 if lunes3 != '' else '(Libre)'}")
        print(f"  Turno 4: {lunes4 if lunes4 != '' else '(Libre)'}")
        print("\nMartes:")
        print(f"  Turno 1: {martes1 if martes1 != '' else '(Libre)'}")
        print(f"  Turno 2: {martes2 if martes2 != '' else '(Libre)'}")
        print(f"  Turno 3: {martes3 if martes3 != '' else '(Libre)'}\n")

    # 6) Ver resumen general
    elif opcion == 4:
        lunes_ocupados = 0
        if lunes1 != "":
            lunes_ocupados += 1
        if lunes2 != "":
            lunes_ocupados += 1
        if lunes3 != "":
            lunes_ocupados += 1
        if lunes4 != "":
            lunes_ocupados += 1
        
        martes_ocupados = 0
        if martes1 != "":
            martes_ocupados += 1
        if martes2 != "":
            martes_ocupados += 1
        if martes3 != "":
            martes_ocupados += 1

        print("\n----------------- Resumen general -----------------\n")
        print(f"Lunes: {lunes_ocupados} turno(s) ocupado(s), {4 - lunes_ocupados} turno(s) libre(s)")
        print(f"Martes: {martes_ocupados} turno(s) ocupado(s), {3 - martes_ocupados} turno(s) libre(s)")

        if lunes_ocupados > martes_ocupados:
            print("\nEl día con más turnos ocupados es el lunes.\n")
        elif martes_ocupados > lunes_ocupados:
            print("\nEl día con más turnos ocupados es el martes.\n")
        else:
            print("\nAmbos días tienen la misma cantidad de turnos ocupados.\n")
    
    elif opcion == 5:
        print("\n¡Hasta luego!\n")
        break