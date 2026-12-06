# Herencia, polimorfismo y duck typing

[Índice general](../README.md) · [Índice del bloque](README.md)

La herencia expresa una relación «es un tipo de». Una subclase puede reutilizar o sobrescribir comportamiento. El polimorfismo permite llamar a la misma operación con objetos distintos.

```python
class Vehiculo:
    def __init__(self, nombre):
        self.nombre = nombre

    def mover(self):
        return "Desplazamiento genérico"

class Coche(Vehiculo):
    def __init__(self, nombre, marchas):
        super().__init__(nombre)
        self.marchas = marchas

    def mover(self):
        return f"{self.nombre} circula"

class Barco:
    def mover(self):
        return "El barco navega"

def iniciar(objeto):
    return objeto.mover()

coche = Coche("Coche A", 5)
print(isinstance(coche, Vehiculo), issubclass(Coche, Vehiculo))  # True True
print(iniciar(coche), iniciar(Barco()))  # Coche A circula El barco navega
```

El barco no hereda de `Vehiculo`: basta con que implemente `mover()`. Ese criterio se conoce como *duck typing*.

```python
class Reloj:
    pass

class Calendario:
    pass

class RelojDigital(Reloj, Calendario):
    pass

print([c.__name__ for c in RelojDigital.mro()])
# ['RelojDigital', 'Reloj', 'Calendario', 'object']
```

## Puntos clave

- En herencia múltiple, el MRO determina dónde se busca cada método.
- `super()` continúa al siguiente punto del MRO, no necesariamente a un padre concreto.
