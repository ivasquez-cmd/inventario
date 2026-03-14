# SISTEMA INVENTARIO

---

# 1. Descripción General

El **Sistema de Inventario** es un programa sencillo desarrollado en **Python** que permite registrar información básica de un producto.

El programa solicita al usuario:

* Nombre del producto
* Cantidad del producto
* Precio del producto

Después de ingresar estos datos, el sistema realiza automáticamente el **cálculo del costo total del inventario**.

El programa también incluye **validaciones** para evitar errores cuando el usuario ingresa datos incorrectos.

---

# 2. ¿Qué hace el programa?

El programa realiza las siguientes acciones:

1. Muestra un mensaje de bienvenida.
2. Solicita el **nombre del producto**.
3. Solicita la **cantidad del producto**.
4. Verifica que la cantidad sea un **número válido mayor que 0**.
5. Solicita el **precio del producto**.
6. Verifica que el precio sea un **número válido mayor que 0**.
7. Calcula el **costo total del inventario**.
8. Muestra el resultado final en pantalla.

---

# 3. Requisitos

Para ejecutar el programa necesitas tener instalado:

* **Python 3.9 o superior**

* **Visual Studio Code** (para abrir el proyecto más fácilmente)

---

# 4. Instalación

(Usando Git)

Si tienes Git instalado puedes ejecutar el siguiente comando:

```
git clone https://github.com/ivasquez-cmd/inventario-ms1.git
```

Esto descargará el proyecto en tu computadora.

---

# 5. Ejecutar el programa

1. Abrir la carpeta del proyecto.
2. Abrir una terminal dentro de esa carpeta.
3. Ejecutar el siguiente comando:

```
python INVENTARIO.py
```

El programa comenzará a ejecutarse en la terminal.

---

# 6. Ejemplo de uso del programa

Cuando ejecutes el programa verás algo similar a esto:

```
Registro de inventario

Sistema de Registro de Inventario
Ingrese el nombre del producto: Laptop
Ingrese la cantidad: 3
Ingrese el precio: 500
```

Luego el sistema mostrará el inventario registrado:

```
Inventario Registrado
---------------------
Producto: Laptop | Precio: 500 | Cantidad: 3 | Total: 1500
```

---

# 7. Validación de errores

El programa incluye validaciones para evitar errores.

### Si el usuario ingresa texto en lugar de números

Ejemplo:

```
Ingrese la cantidad: diez
```

El sistema mostrará:

```
Error: debe ingresar un número válido.
```

---

### Si el usuario ingresa números menores o iguales a 0

Ejemplo:

```
Ingrese la cantidad: 0
```

El sistema mostrará:

```
Error: la cantidad debe ser mayor que 0. Intente nuevamente.
```

---

# 8. Estructura del proyecto

El proyecto contiene los siguientes archivos principales:

```
inventario.py
README.md
```

**inventario.py**

Contiene todo el código del programa que permite registrar el inventario.

**README.md**

Archivo de documentación que explica cómo instalar y usar el programa.

---

# 9. Autor

Proyecto desarrollado por:

**Isaac Vasquez**
Estudiante de programación

Correo : id.vasquez999@gmail.com

## Diagrama de Flujo

El siguiente diagrama muestra la lógica del programa:

![alt text](image.png)

