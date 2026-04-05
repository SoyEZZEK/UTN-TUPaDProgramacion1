# Ejercicio 4: "Escape Room: La Bóveda"



import time # Para simular procesos con pausas en la opción de hackear el panel

# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
turno = 1
racha_forzar = 0


print("\n-------------------------- Escape Room: La Bóveda --------------------------\n")

print("Sos un agente que intenta abrir una bóveda con 3 cerraduras.")
print("Tenés energía y tiempo limitados.")
print("Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.\n")

while True:
    print("-"*76)
    nombre_agente = input("\nIngrese el nombre de su agente: ").strip()
    if nombre_agente == "" or not nombre_agente.isalpha():
        print("\nError: El nombre del agente solo puede contener letras y no puede estar vacío.\n")
        continue
    break

while True:
    if energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
        print(f"\n--------------------------------- Turno: {turno} ---------------------------------\n")

        # Mostrar estado
        print(f"Energia: {energia} | Tiempo restante: {tiempo} | Cerraduras abiertas: {cerraduras_abiertas}\n")

        print("Opciones:\n")
        print("1) Intentar forzar una cerradura (costo: -20 energia, -2 tiempo)")
        print("2) Hackear panel (costo: -10 energia, -3 tiempo)")
        print("3) Descansar (costo: +15 energia (máx 100), -1 tiempo)")

        input_opcion = input("\nSeleccione una opción (1-3): ").strip()
        if not input_opcion.isdigit() or int(input_opcion) < 1 or int(input_opcion) > 3:
            print("\nError: Ingrese un número válido (1-3).\n")
            continue

        opcion = int(input_opcion)

        if opcion == 1: # Forzar cerradura
            print("\n-------------------- Intentando forzar una cerradura... --------------------\n")

            energia -= 20
            tiempo -= 2

            for delay in range(1, 4):
                time.sleep(1)
                print("...")
            time.sleep(1)

            # Regla anti-spam
            if racha_forzar == 2:
                alarma = True
                print("¡La cerradura se trabó por forzarla demasiadas veces seguidas!\n")
                racha_forzar = 0
            
            # Riesgo de alarma si la energia es menor a 40
            else:
                if energia < 40:
                    print("\n¡Riesgo de alarma por baja energía!")
                
                    while True:
                        riesgo_str = input("\nIngresa un número del 1 al 3: ").strip()    
                        if riesgo_str.isdigit() and 1 <= int(riesgo_str) <= 3:
                            riesgo = int(riesgo_str)
                            break
                        print("Error: Ingrese un número válido entre 1 y 3.")
                        
                    if riesgo == 3:
                        alarma = True
                        print("\n¡Alarma activada!")

                # Si no hay alarma
                if not alarma:
                    cerraduras_abiertas += 1
                    print(f"\n¡Cerradura {cerraduras_abiertas} forzada con éxito!")

            racha_forzar += 1
            turno += 1

            time.sleep(2)

        elif opcion == 2: # Hackear panel
            print("\n-------------------- Intentando hackear el panel... --------------------")

            energia -= 10
            tiempo -= 3

            for paso in range (1, 5):
                print(f"\nPaso {paso}/4.")
                time.sleep(1)
                print(f"  Agregando letra al código...")
                codigo_parcial += "A"
                time.sleep(1)
            
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print(f"\n¡Cerradura {cerraduras_abiertas} hackeada con éxito!")
                codigo_parcial = ""
            else:
                time.sleep(1)
                print("\nHackeo completado.")
                time.sleep(2)
                print("Faltan 4 pasos más para abrir la cerradura.")
        
            racha_forzar = 0
            turno += 1

            time.sleep(2)
        
        elif opcion == 3: # Descansar
            print("\n------------------------------ Descansando... ------------------------------\n")

            energia += 15
            if energia > 100:
                energia = 100
            
            tiempo -= 1

            for delay in range(1, 4):
                time.sleep(1)
                print("...")
            time.sleep(1)
            print("\n¡Energía recuperada!")
            time.sleep(2)

            racha_forzar = 0
            turno += 1

    elif cerraduras_abiertas == 3:
        print("\n" + "-"*76)
        print(f"\n¡Felicidades, agente {nombre_agente}! Has abierto las 3 cerraduras y escapaste de la bóveda con éxito.\n")
        break

    elif energia <= 0:
        print("-"*76)
        print("\nTe haz quedado sin energía. ¡Has perdido!\n")
        break
    elif tiempo <= 0:
        print("-"*76)
        print("\nSe ha acabado el tiempo. ¡Has perdido!\n")
        break
    elif alarma:
        print("-"*76)
        print("\n¡La alarma se ha activado! ¡Has perdido!\n")
        break