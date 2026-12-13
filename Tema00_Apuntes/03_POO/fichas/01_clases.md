# Clases: cómo definir una clase

[Índice de POO](../README.md)

Una clase define qué datos y operaciones tendrán los objetos de ese tipo. La definición de la clase y la creación de un objeto son pasos distintos.

## Cómo reconocerlo en un ejercicio

«Definir una clase Producto», «modelar un vehículo» o «crear una clase con estos atributos y métodos».

## Cómo hacerlo, paso a paso

1. Elegir un nombre singular para el tipo, por ejemplo `Producto`.
2. Escribir `class Producto:`. Los dos puntos abren el bloque indentado de la clase.
3. Escribir ahí sus métodos. Si todavía está vacía, `pass` sirve de marcador provisional.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/01_clases_y_objetos.py)**: Se define la clase `Perro` y se crean dos instancias a partir de ella.

```python
class Producto:
    def describir(self):
        return "Producto del catálogo"

print(Producto.__name__)  # Nombre de la clase; no se ha creado un producto.
```

Salida:

```text
Producto
```

## Qué conviene recordar

No se escribe `class Producto()` para crear un objeto; se escribe `Producto()` fuera del encabezado de la clase. [Objetos e instancias](02_objetos.md).

## Del enunciado al esquema de clases

En el **proyecto 1** aparecen dos clases con papeles distintos: `SensorVibracion` guarda una lectura y `AnalizadorVibracion` evalúa un sensor. Antes de programar, se anota una línea por clase: **archivo → datos que guarda → métodos que ofrece**. `main.py` las usa; no es necesario definirlas allí.
