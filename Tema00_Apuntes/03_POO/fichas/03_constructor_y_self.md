# Constructor de clase: inicialización con __init__ y self

[Índice de POO](../README.md)

En clase se llama constructor a `__init__`. En Python, `__init__` inicializa la instancia que se acaba de crear; `self` representa esa instancia.

## Cómo reconocerlo en un ejercicio

«El objeto se crea con un nombre y un precio», «inicializar los atributos» o «cada objeto tendrá su propio estado».

## Cómo hacerlo, paso a paso

1. Escribir `def __init__(self, nombre, unidades):` dentro de la clase.
2. Guardar cada valor que deba mantenerse: `self.nombre = nombre`. A la izquierda va el atributo; a la derecha, el parámetro recibido.
3. Al llamar a `Producto("Cable", 3)`, pasar `"Cable"` y `3`. Python aporta `self` automáticamente.

## Ejemplo

```python
class Producto:
    def __init__(self, nombre, unidades):
        self.nombre = nombre
        self.unidades = unidades

producto = Producto("Cable", 3)
print(producto.nombre, producto.unidades)
```

Salida:

```text
Cable 3
```

## Qué conviene recordar

`nombre = nombre` no guarda nada en el objeto. `__init__` no debe devolver un valor distinto de `None`.
