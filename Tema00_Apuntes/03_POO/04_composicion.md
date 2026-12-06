# Composición y listas de objetos

[Índice general](../README.md) · [Índice del bloque](README.md)

Una clase compone objetos de otra cuando los utiliza como partes de su propio estado. Un palé contiene cajas; no es una caja.

## Cómo funciona

Un palé puede contener varias cajas. La lista se inicializa vacía cuando se crea el palé y cada llamada a `pale.agregar(caja)` recibe **una caja completa**, no solo su peso. Así el palé conserva el objeto y puede consultar sus atributos.

En `sum(caja.peso_kg for caja in self._cajas)`, `for caja in self._cajas` recorre las cajas, `caja.peso_kg` obtiene un número de cada una y `sum()` agrega esos números. Sin cajas, no hay números que sumar y el resultado es `0`.

```python
class Caja:
    def __init__(self, peso_kg):
        self.peso_kg = peso_kg

class Pale:
    def __init__(self):
        # Cada objeto Pale crea su propia lista.
        self._cajas = []

    def agregar(self, caja):
        # append incorpora la referencia al objeto Caja como un elemento más.
        self._cajas.append(caja)

    def peso_total(self):
        # Se suman los pesos, no los objetos Caja.
        return sum(caja.peso_kg for caja in self._cajas)

    @property
    def cajas(self):
        return tuple(self._cajas)

pale = Pale()
print(pale.peso_total())  # 0: palé vacío.
pale.agregar(Caja(2.5))
pale.agregar(Caja(3.0))
print(len(pale.cajas), pale.peso_total())  # 2 5.5
print(len(Pale().cajas))  # 0: cada palé tiene su propia lista.
```

## Puntos clave

- La propiedad devuelve una tupla para no exponer la lista interna.
- Eso no vuelve inmutables las cajas que contiene.
- La [herencia](06_herencia_y_polimorfismo.md) representa una relación distinta: «es un tipo de».
