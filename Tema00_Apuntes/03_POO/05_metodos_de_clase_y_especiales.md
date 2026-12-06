# Métodos de clase, estáticos y especiales

[Índice general](../README.md) · [Índice del bloque](README.md)

Un método de instancia recibe `self`. Uno de clase recibe `cls` y permite, por ejemplo, construir una instancia a partir de texto. Uno estático no recibe ninguno de los dos argumentos automáticamente.

```python
class Producto:
    def __init__(self, nombre, unidades):
        self.nombre = nombre
        self.unidades = unidades

    @classmethod
    def desde_csv(cls, linea):
        nombre, unidades = linea.split(",", 1)
        return cls(nombre, int(unidades))

    @staticmethod
    def existencias_validas(unidades):
        return unidades >= 0

    def __str__(self):
        return f"{self.nombre}: {self.unidades} ud."

    def __repr__(self):
        return f"Producto({self.nombre!r}, {self.unidades!r})"

producto = Producto.desde_csv("Cable,3")
print(producto)                                  # Cable: 3 ud.
print(repr(producto))                            # Producto('Cable', 3)
print(Producto.existencias_validas(-1))          # False
```

## Puntos clave

- `__str__` produce una representación legible; `__repr__` resulta útil para depurar.
- `__eq__`, `__lt__`, `__gt__`, `__add__` y `__sub__` definen el comportamiento de `==`, `<`, `>`, `+` y `-`.
- Cuando un método de operador no admite el otro tipo, puede devolver `NotImplemented` para dejar que Python pruebe la operación alternativa.
