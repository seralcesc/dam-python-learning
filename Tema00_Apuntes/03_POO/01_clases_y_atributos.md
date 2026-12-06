# Clases, objetos y atributos

[Índice general](../README.md) · [Índice del bloque](README.md)

Una clase define datos y comportamiento. Cada instancia tiene sus propios atributos asignados mediante `self`; los atributos de clase se consultan en común mientras no se oculten en la instancia.

```python
class Coche:
    ruedas = 4

    def __init__(self, modelo):
        self.modelo = modelo

    def describir(self):
        return f"{self.modelo}: {self.ruedas} ruedas"

coche_a = Coche("A")
coche_b = Coche("B")
print(coche_a.describir(), coche_b.describir())  # A: 4 ruedas B: 4 ruedas
Coche.ruedas = 5
print(coche_a.ruedas, coche_b.ruedas)  # 5 5
coche_a.ruedas = 3
print(coche_a.ruedas, coche_b.ruedas, Coche.ruedas)  # 3 5 5
```

## De dónde sale el valor de un atributo

En el ejemplo, `coche_a.ruedas` se encuentra primero en el propio coche. `coche_b` no tiene ese atributo de instancia, así que lee el valor de `Coche.ruedas`.

```python
class Coche:
    ruedas = 4

a = Coche()
b = Coche()
a.ruedas = 3
Coche.ruedas = 6
print(a.ruedas, b.ruedas, Coche.ruedas)  # 3 6 6
```

El cambio en la clase alcanza a las instancias que siguen leyendo el atributo común. No sustituye el valor individual de `a`.

## Puntos clave

- `__init__` inicializa la instancia y `self` representa el objeto que está recibiendo la llamada.
- Asignar `coche_a.ruedas` no modifica `Coche.ruedas`.
- Las listas mutables que deben ser independientes se crean en `__init__`, no como atributos de clase.
