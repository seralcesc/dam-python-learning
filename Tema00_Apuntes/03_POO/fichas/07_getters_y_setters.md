# Getters y setters: leer y validar con @property

[Índice de POO](../README.md)

El getter controla la lectura y el setter controla la asignación. Con `@property`, desde fuera se usa `producto.precio`, sin paréntesis.

## Cómo reconocerlo en un ejercicio

«Validar al cambiar el precio», «crear getters y setters», «solo lectura» o «no permitir valores negativos». Si el profesor exige métodos `get_precio()` y `set_precio()` explícitos, se respeta esa interfaz: no es la misma sintaxis que `@property`.

## Cómo hacerlo, paso a paso

1. Escribir `@property` justo encima de `def precio(self):` y devolver el atributo interno, por ejemplo `self._precio`.
2. Escribir `@precio.setter` sobre otro `def precio(self, valor):`. `valor` recibe lo que está a la derecha de `producto.precio = ...`.
3. Validar antes de guardar en `self._precio`. Para validar también al construir, usar `self.precio = precio` en `__init__`.
4. Probar una asignación válida y otra inválida. Para solo lectura, no se define setter y se inicializa el atributo interno directamente.

## Ejemplo

```python
class Producto:
    def __init__(self, precio):
        self.precio = precio  # Se reutiliza el setter.

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = valor

producto = Producto(12)
producto.precio = 15
print(producto.precio)
try:
    producto.precio = -1
except ValueError:
    print("Precio conservado:", producto.precio)
```

Salida:

```text
15
Precio conservado: 15
```

## Qué conviene recordar

Dentro del setter no se escribe `self.precio = valor`: eso llama al mismo setter otra vez. Se escribe `self._precio = valor`.
