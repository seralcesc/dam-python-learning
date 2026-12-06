# Composición y listas de objetos

[Índice general](../README.md) · [Índice del bloque](README.md)

Una clase compone objetos de otra cuando los utiliza como partes de su propio estado. Un palé contiene cajas; no es una caja.

```python
class Caja:
    def __init__(self, peso_kg):
        self.peso_kg = peso_kg

class Pale:
    def __init__(self):
        self._cajas = []

    def agregar(self, caja):
        self._cajas.append(caja)

    def peso_total(self):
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
