# Ejercicio 1: "Caja del Kiosco"
# Simular una compra con validaciones y cálculo de total.



# 1) Pedir nombre del cliente (solo letras, sin espacios)
while True:
    nombre_cliente = input("Ingrese nombre del cliente: ").strip()

    if nombre_cliente == "":
        print("Error: El nombre no puede estar vacío.")
        continue # Repite el ciclo while para pedir el nombre nuevamente
    
    if nombre_cliente.isalpha():
        break
    else:
        print("Error: El nombre solo puede contener letras (sin espacios).")

# 2) Pedir cantidad de productos
while True:
    cantidad_str = input("Ingrese cantidad de productos a comprar: ").strip()
    
    if cantidad_str.isdigit() and int(cantidad_str) > 0: #
        cantidad = int(cantidad_str)
        break
    else:
        print("Error: Debe ingresar un número entero positivo.")

# Variables para acumular totales
total_sin_descuento = 0.0
total_con_descuento = 0.0
ahorro_total = 0.0

# 3) Por cada producto
for i in range(1,cantidad+1):
    print(f"\n--- Producto {i} ---")
    
    # Pedir precio
    while True:
        precio_str = input("Ingrese el precio del producto: ").strip()
        if precio_str.isdigit() and int(precio_str) > 0:
            precio = int(precio_str)
            break
        else:
            print("Error: Debe ingresar un número entero positivo.")
    
    # Pedir descuento
    while True:
        descuento = input("¿El producto tiene descuento? (S/N): ").strip().lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Error: Debe ingresar solo 's' o 'n'.")
    
    # Aplicar descuento si corresponde
    if descuento == "s":
        precio_final = precio * 0.9   # 10% de descuento
        ahorro = precio - precio_final
    else:
        precio_final = precio
        ahorro = 0.0
    
    # Acumular totales
    total_sin_descuento += precio
    total_con_descuento += precio_final
    ahorro_total += ahorro

    # Mostrar la información del producto
    print(f"\nProducto {i} - Precio: {precio}   Descuento (S/N): {descuento}")

# 4) Mostrar resultados finales
print("\n" + "-" * 50)
print(f"Cliente: {nombre_cliente}")
print(f"Cantidad de productos: {cantidad}")
print("-" * 50)

print(f"Total sin descuentos: ${total_sin_descuento:.2f}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${total_con_descuento / cantidad:.2f}")
print("-" * 50)