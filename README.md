# 📦 Sistema de Inventario en Python

Este proyecto es un sistema básico de inventario desarrollado en Python. Permite registrar productos, visualizar el inventario y calcular estadísticas de forma sencilla desde la terminal.

---

## 🚀 Características

* ✅ Agregar productos al inventario
* ✅ Validación de datos (evita errores de entrada)
* ✅ Mostrar lista de productos
* ✅ Calcular estadísticas del inventario
* ✅ Menú interactivo en consola

---

## 🛠️ Tecnologías utilizadas

* Python 3
* Programación estructurada
* Manejo de errores con `try` / `except`

---

## 📋 Estructura del programa

El sistema está organizado en funciones:

* `pedir_texto()` → Valida que el usuario ingrese texto no vacío
* `agregar_producto()` → Permite registrar productos
* `mostrar_inventario()` → Muestra todos los productos
* `calcular_estadisticas()` → Calcula métricas del inventario
* `mostrar_menu()` → Muestra el menú principal
* `ejecutar_sistema()` → Controla el flujo del programa

---

## ⚙️ Validaciones implementadas

El sistema incluye validaciones para evitar errores comunes:

* ❌ No permite campos vacíos
* ❌ No permite letras en precio o cantidad
* ❌ No permite números negativos

Ejemplo de validación:

```python
while True:
    try:
        precio = float(input("Precio: "))
        if precio < 0:
            print("El precio no puede ser negativo.")
        else:
            break
    except ValueError:
        print("Error: Debes ingresar un número válido.")
```

---

## 📊 Funcionalidades

### 1. Agregar producto

Permite ingresar:

* Nombre
* Precio
* Cantidad

---

### 2. Mostrar inventario

Lista todos los productos con:

* Nombre
* Precio (formato decimal)
* Cantidad

---

### 3. Calcular estadísticas

Muestra:

* 💰 Valor total del inventario
* 📦 Total de unidades
* 🧾 Número de productos distintos

---

## ▶️ Cómo ejecutar el programa

1. Asegúrate de tener Python instalado
2. Guarda el archivo como `inventario.py`
3. Ejecuta en la terminal:

```bash
python inventario.py
```

---

## 📌 Ejemplo de uso

```
=== MENÚ DE INVENTARIO ===
1. Agregar producto
2. Mostrar inventario
3. Calcular estadísticas
4. Salir
```

---

## 📁 Estructura del proyecto

```
inventario/
│
├── inventario.py
└── README.md
```

---

## 🧠 Aprendizajes

Este proyecto aplica conceptos clave como:

* Uso de funciones
* Ciclos `while`
* Condicionales `if/elif/else`
* Manejo de errores
* Estructuras de datos (listas y diccionarios)

---

## 🔮 Mejoras futuras

* Guardar inventario en archivo (JSON o TXT)
* Editar o eliminar productos
* Interfaz gráfica
* Validación del menú con números

---

## 👨‍💻 Autor

Proyecto desarrollado por **Isaac Vasquez**

---

## 📄 Licencia

Este proyecto es de uso educativo.
