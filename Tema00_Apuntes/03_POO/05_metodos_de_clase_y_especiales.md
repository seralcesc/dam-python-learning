# Métodos de clase, estáticos y especiales

[Índice general](../README.md) · [Índice del bloque](README.md)

Un método de instancia recibe `self`. Uno de clase recibe `cls` y permite, por ejemplo, construir una instancia a partir de texto. Uno estático no recibe ninguno de los dos argumentos automáticamente.

## Cómo funciona

Las tres formas de método se distinguen por el dato que Python proporciona automáticamente:

| Forma | Primer dato automático | Caso típico |
| --- | --- | --- |
| Método de instancia | `self`: el objeto concreto. | Leer o cambiar sus atributos. |
| `@classmethod` | `cls`: la clase usada en la llamada. | Crear una instancia desde otro formato. |
| `@staticmethod` | Ninguno. | Comprobar un dato sin acceder a una instancia. |

En `Producto.desde_csv("Cable,3")` el argumento explícito es una cadena. El método corta la cadena en dos partes, convierte `"3"` a entero y devuelve `cls(nombre, int(unidades))`, es decir, un objeto de la clase recibida.

```python
class Producto:
    def __init__(self, nombre, unidades):
        self.nombre = nombre
        self.unidades = unidades

    @classmethod
    def desde_csv(cls, linea):
        # La coma separa el nombre y la cantidad; 1 limita a un corte.
        nombre, unidades = linea.split(",", 1)
        # cls construye un objeto de la clase que recibió la llamada.
        return cls(nombre, int(unidades))

    @staticmethod
    def existencias_validas(unidades):
        return unidades >= 0

    def __str__(self):
        return f"{self.nombre}: {self.unidades} ud."

    def __repr__(self):
        return f"Producto({self.nombre!r}, {self.unidades!r})"

producto = Producto.desde_csv("Cable,3")
# print utiliza la representación legible definida en __str__.
print(producto)                                  # Cable: 3 ud.
print(repr(producto))                            # Producto('Cable', 3)
print(Producto.existencias_validas(-1))          # False
```

## Puntos clave

- `__str__` produce una representación legible; `__repr__` resulta útil para depurar.
- `__eq__`, `__lt__`, `__gt__`, `__add__` y `__sub__` definen el comportamiento de `==`, `<`, `>`, `+` y `-`.
- Cuando un método de operador no admite el otro tipo, puede devolver `NotImplemented` para dejar que Python pruebe la operación alternativa.
