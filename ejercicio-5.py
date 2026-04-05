# Ejercicio 5: "Escape Room: 'La Arena del Gladiador'"



import time # Para simular procesos con pausas

# Variables iniciales
vida_gladiador = 100
vida_enemigo = 100
pociones = 3
danio_base_ataque_pesado = 15
danio_base_enemigo = 12
turno_gladiador = True # True: turno del gladiador, False: turno del enemigo

print("\n-------------------- Escape Room: La Arena del Gladiador -------------------\n")

print("Bienvenido a la Arena.")
print("Enfrentarás a un enemigo en combate por turnos.")
print("Reduce su vida a cero antes de que él reduzca la tuya.\n")

while True:
    print("-"*76)
    nombre = input("\nIngrese el nombre del Gladiador: ").strip()
    if nombre == "" or not nombre.isalpha():
        print("\nError: El nombre del Gladiador solo puede contener letras y no puede estar vacío.\n")
        continue
    break

print(f"\n¡Bienvenido a la Arena, {nombre}!\n")
time.sleep(2)

print("---------------------------- INICIO DEL COMBATE ----------------------------")

while True:
    if vida_gladiador <= 0:
        print(f"\nDERROTA. {nombre} ha caído en combate.\n")
        break

    if vida_enemigo <= 0:
        print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.\n")
        break

    # Mostrar estado actual
    print(f"\n{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}\n")

    if turno_gladiador:
        print("Elige acción:\n")
        print("1) Ataque Pesado")
        print("2) Ráfaga Veloz")
        print("3) Curar")

        input_opcion = input("\nOpción (1-3): ").strip()
        if not input_opcion.isdigit() or int(input_opcion) < 1 or int(input_opcion) > 3:
            print("\nError: Ingrese un número válido (1-3).\n")
            continue

        opcion = int(input_opcion)

        if opcion == 1: # Ataque Pesado
            print("\n¡Ataque Pesado!")
            time.sleep(1)
            
            if vida_enemigo < 20:
                danio = danio_base_ataque_pesado * 1.5
                print("¡Golpe Crítico!")
            else:
                danio = danio_base_ataque_pesado
            
            vida_enemigo -= danio
            print(f"¡Atacaste al enemigo por {danio} puntos de daño!")

        elif opcion == 2: # Ráfaga Veloz
            print("\n¡Inicias una ráfaga de golpes!")
            time.sleep(1)
            
            for golpe in range(1, 4):
                print(f"> Golpe conectado por 5 de daño")
                vida_enemigo -= 5
                time.sleep(0.8)
            
            print("¡Ráfaga completada!")

        elif opcion == 3: # Curar
            print("\n¡Intentando curar!")
            time.sleep(1)
            
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
                print("¡Te curaste +30 HP!")
            else:
                print("¡No quedan pociones! Pierdes el turno.")

        turno_gladiador = False

    else: # Turno del Enemigo
        print("¡El enemigo contraataca!")
        time.sleep(1)
        vida_gladiador -= danio_base_enemigo
        print(f"¡El enemigo te atacó por {danio_base_enemigo} puntos de daño!")
        turno_gladiador = True

    time.sleep(3)

    print("\n" + "-"*76)