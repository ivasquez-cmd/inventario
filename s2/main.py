# ==========================================
# SISTEMA DE INVENTARIO
# ==========================================

# Lista global para almacenar los productos
inventario = []


# ------------------------------------------
# FUNCIONES DE UTILIDAD (VALIDACIONES)
# ------------------------------------------
def pedir_texto(mensaje):
    """Solicita un texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("El campo no puede estar vacío.")


# ------------------------------------------
# FUNCIÓN: AGREGAR PRODUCTO
# ------------------------------------------
def agregar_producto():
    """Agrega un nuevo producto al inventario."""
    print("\n--- Agregar Producto ---")

    nombre = pedir_texto("Nombre del producto: ")

    # VALIDACIÓN DEL PRECIO
    while True:
        try:
            precio = float(input("Precio: "))
            if precio < 0:
                print("El precio no puede ser negativo.")
            else:
                break
        except ValueError:
            print("Error: Debes ingresar un número válido.")

    # VALIDACIÓN DE LA CANTIDAD
    while True:
        try:
            cantidad = int(input("Cantidad: "))
            if cantidad < 0:
                print("La cantidad no puede ser negativa.")
            else:
                break
        except ValueError:
            print("Error: Debes ingresar un número entero válido.")

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }

    inventario.append(producto)
    print("Producto agregado correctamente.\n")


# ------------------------------------------
# FUNCIÓN: MOSTRAR INVENTARIO
# ------------------------------------------
def mostrar_inventario():
    """Muestra todos los productos registrados."""
    print("\n--- Inventario ---")

    if not inventario:
        print("El inventario está vacío.\n")
        return

    for i, producto in enumerate(inventario, start=1):
        print(
            f"{i}. Producto: {producto['nombre']} | "
            f"Precio: {producto['precio']:.2f} | "
            f"Cantidad: {producto['cantidad']}"
        )
    print()


# ------------------------------------------
# FUNCIÓN: CALCULAR ESTADÍSTICAS
# ------------------------------------------
def calcular_estadisticas():
    """Calcula métricas del inventario."""
    print("\n--- Estadísticas ---")

    if not inventario:
        print("No hay productos en el inventario.\n")
        return

    valor_total = 0
    total_unidades = 0

    for producto in inventario:
        valor_total += producto["precio"] * producto["cantidad"]
        total_unidades += producto["cantidad"]

    total_productos = len(inventario)

    print(f"Valor total del inventario: {valor_total:.2f}")
    print(f"Total de unidades: {total_unidades}")
    print(f"Número de productos distintos: {total_productos}\n")


# ------------------------------------------
# FUNCIÓN: MENÚ PRINCIPAL
# ------------------------------------------
def mostrar_menu():
    """Imprime el menú principal."""
    print("=== MENÚ DE INVENTARIO ===")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Calcular estadísticas")
    print("4. Salir")


def ejecutar_sistema():
    """Controla el flujo principal del programa."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            calcular_estadisticas()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente nuevamente.\n")


# ------------------------------------------
# PUNTO DE ENTRADA
# ------------------------------------------
if __name__ == "__main__":
    ejecutar_sistema()