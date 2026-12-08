# Métodos de clase: @classmethod y cls

[Índice de POO](../README.md)

Un método de clase recibe automáticamente en `cls` la clase con la que se hizo la llamada. Un uso habitual es ofrecer una forma alternativa de crear el objeto.

## Cómo reconocerlo en un ejercicio

«Crear un producto a partir de una línea CSV» o «añadir un constructor alternativo».

## Cómo hacerlo, paso a paso

1. Escribir `@classmethod` y poner `cls` como primer parámetro.
2. Transformar los datos recibidos al formato que espera `__init__`.
3. Usar `return cls(...)` para crear el objeto de esa clase.

## Ejemplo

```python
class Producto:
    def __init__(self, nombre, unidades):
        self.nombre = nombre
        self.unidades = unidades

    @classmethod
    def desde_csv(cls, linea):
        nombre, unidades = linea.split(",", 1)
        return cls(nombre, int(unidades))

producto = Producto.desde_csv("Cable,3")
print(producto.nombre, producto.unidades)
```

Salida:

```text
Cable 3
```

## Qué conviene recordar

`cls` es la clase, no un producto concreto. Con `cls(...)`, una clase hija que pueda usar esos argumentos puede heredar el constructor alternativo.
