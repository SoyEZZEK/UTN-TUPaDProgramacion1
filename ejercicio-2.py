# Ejercicio 2: "Acceso al Campus y Menú Seguro"
# Login con intentos + menú de acciones con validación estricta



# 1) Credenciales fijas
USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"

intentos = 1
acceso = False

# 2) Permitir máximo 3 intentos para ingresar las credenciales correctas
while intentos <= 3:
    print(f"\n------- Intento {intentos} de 3 -------\n")
    usuario = input("Ingrese su nombre de usuario: ").strip()
    clave = input("Ingrese su contraseña: ").strip()
    if usuario != USUARIO_CORRECTO or clave != CLAVE_CORRECTA:
        print("\nUsuario o contraseña incorrectos.")
        intentos += 1
        # 3) Bloquear la cuenta si falla 3 veces
        if intentos > 3:
            print("Cuenta bloqueada.\n")
    else:
        print("\n¡Bienvenido al campus virtual!\n")
        acceso = True
        break

# 4) Si las credenciales son correctas, mostrar menú de acciones
while acceso == True:
    print("--------------------- Menú de acciones ---------------------")
    print("1) Ver estado -- 2) Cambiar clave -- 3) Mensaje -- 4) Salir")
    print("-"*60)

    opcion_str = input("\nSeleccione una opción (1-4): ").strip()

    # 5) Validación del menú
    if not opcion_str.isdigit(): # Revisa que la opción ingresada sea un número
        print("\nError: Ingrese un número valido.\n")
        continue

    opcion = int(opcion_str)

    if opcion > 4 or opcion < 1: # Revisa que la opción esté dentro del rango permitido (1-4)
        print("\nError: Opción fuera de rango. Ingrese un número entre 1 y 4.\n")
        continue

    if opcion == 1:
        print("\nEstado: Inscripto.\n")
    elif opcion == 2:
        while True:
            clave_nueva =input("\nNueva clave: ").strip()

            if len(clave_nueva) < 6: # Revisa que la clave tenga al menos 6 caracteres
                print("\nError: La nueva clave debe tener al menos 6 caracteres.\n")
                print("-"*60)
                continue

            confirmacion = input("Confirme la nueva clave: ").strip()

            if  confirmacion != clave_nueva:
                print("\nError: Las claves no coinciden.\n")
                print("-"*60)
                continue
            elif clave_nueva == CLAVE_CORRECTA:
                print("\nError: La nueva clave no puede ser igual a la anterior.\n")
                print("-"*60)
                continue
            else:
                print("\nClave cambiada exitosamente.\n")
                CLAVE_CORRECTA = clave_nueva # Actualiza la clave correcta para futuros intentos
                break
    elif opcion == 3:
        print("\n'Si fallas, felicidades, la mayoría de las personas ni siquiera lo intentan.'\n")
    elif opcion == 4:
        print("\n¡Hasta luego!\n")
        break