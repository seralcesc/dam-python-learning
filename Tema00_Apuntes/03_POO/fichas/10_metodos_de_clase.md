# Métodos de clase: @classmethod y cls

[Índice de POO](../README.md)

Un método de clase recibe automáticamente en `cls` la clase con la que se hizo la llamada. Un uso habitual es ofrecer una forma alternativa de crear el objeto.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Constructor alternativo», «crear desde CSV» | `@classmethod` permite convertir esos datos y construir la instancia con `cls(...)`. |
| «Comprobar unidades sin acceder a la clase ni al objeto» | Consultar [métodos estáticos](09_metodos_estaticos.md). |

## Cómo hacerlo, paso a paso

1. Escribir `@classmethod` justo encima de `def desde_csv(cls, linea):`.
2. Separar y convertir los datos recibidos al formato de `__init__`.
3. Devolver `cls(nombre, int(unidades))`. La llamada `Producto.desde_csv("Cable,3")` no pasa `cls` explícitamente.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/07_metodos_especiales_y_dunder.py)**: Bloque 2: `cls(...)` permite crear instancias desde un año de nacimiento o una línea de texto.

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

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Se intenta leer `self.nombre` en el constructor alternativo. | Todavía no hay una instancia. Se están preparando los valores para crearla con `cls(...)`. |
| El método devuelve el texto, no un producto. | Comprobar si el objetivo es construir una instancia; en ese caso se devuelve `cls(...)`. |
| Se escribe `return Producto(...)` en vez de `return cls(...)`. | Puede funcionar para Producto, pero fijar el nombre impide reutilizar bien el método con subclases compatibles. |

**Comprobación rápida.** Comprobar el tipo y los atributos de lo que devuelve el método.
