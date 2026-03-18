# ----------------------------------------
# REGISTRO DE INVENTARIO
# ----------------------------------------

print("Registro de inventario")
print("\nSistema de Registro de Inventario")

# ----------------------------------------
# REGISTRO DEL PRODUCTO
# ----------------------------------------

# Solicitar el nombre del producto
nombre = input("Ingrese el nombre del producto: ")

# ----------------------------------------
# VALIDACIÓN DE LA CANTIDAD
# ----------------------------------------

while True:
    try:
        # Intentar convertir el dato ingresado a número entero
        cantidad = int(input("Ingrese la cantidad: "))
        
        # Verificar que la cantidad sea mayor que 0
        if cantidad > 0:
            break
        else:
            print("Error: la cantidad debe ser mayor que 0. Intente nuevamente.")
    
    except ValueError:
        # Mensaje si el usuario ingresa texto
        print("Error: debe ingresar un número válido.")

# ----------------------------------------
# VALIDACIÓN DEL PRECIO
# ----------------------------------------

while True:
    try:
        # Intentar convertir el dato ingresado a número decimal
        precio = float(input("Ingrese el precio: "))
        
        # Verificar que el precio sea mayor que 0
        if precio > 0:
            break
        else:
            print("Error: el precio debe ser mayor que 0. Intente nuevamente.")
    
    except ValueError:
        # Mensaje si el usuario ingresa texto
        print("Error: debe ingresar un número válido.")

# ----------------------------------------
# CÁLCULO DEL COSTO TOTAL
# ----------------------------------------

costo_total = precio * cantidad

# ----------------------------------------
# MOSTRAR INVENTARIO REGISTRADO
# ----------------------------------------

print("\nInventario Registrado")
print("---------------------")
print("Producto:", nombre, "| Precio:", precio, "| Cantidad:", cantidad, "| Total:", costo_total)

