# Constructor de clase: inicialización con __init__ y self

[Índice de POO](../README.md)

En clase se llama constructor a `__init__`. En Python, `__init__` inicializa la instancia que se acaba de crear; `self` representa esa instancia.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Se crea con nombre y unidades» | Esos valores son parámetros de `__init__`. |
| «Cada producto guarda su nombre» | Debe quedarse en `self.nombre`, no solo en una variable local. |

## Cómo hacerlo, paso a paso

1. Escribir `def __init__(self, nombre, unidades):` dentro de la clase. `self` lo pasa Python; `nombre` y `unidades` los aporta quien llama.
2. Guardar lo que haga falta después con `self.nombre = nombre`: izquierda, atributo del objeto; derecha, parámetro recibido.
3. Crear `Producto("Cable", 3)` y comprobar los atributos desde fuera.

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

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| El atributo no existe al imprimirlo. | Comprobar que se escribió `self.nombre = nombre`, no `nombre = nombre`. |
| Falta un argumento o sobran argumentos. | Comparar la llamada con la firma sin contar `self`: `Producto("Cable", 3)` lleva dos argumentos. |
| El constructor devuelve un valor. | `__init__` inicializa el objeto. No debe usar `return` para devolver un producto ni otro valor distinto de `None`. |

**Comprobación rápida.** Crear dos productos con datos distintos y comprobar que cada uno conserva los suyos.
