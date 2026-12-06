# Herencia, polimorfismo y duck typing

[Índice general](../README.md) · [Índice del bloque](README.md)

La herencia expresa una relación «es un tipo de». Una subclase puede reutilizar o sobrescribir comportamiento. El polimorfismo permite llamar a la misma operación con objetos distintos.

## Cómo funciona

La herencia permite reutilizar una parte común. `class Coche(Vehiculo):` indica que un coche es un tipo de vehículo. En el inicializador, `super().__init__(nombre)` delega la preparación del nombre y después `Coche` añade su propio atributo `marchas`.

Sobrescribir significa definir en la subclase un método con el mismo nombre que el heredado. Cuando se llama a `mover()` sobre un coche se utiliza la versión de `Coche`. En cambio, la función `iniciar(objeto)` solo necesita que el argumento sepa responder a `mover()`; no exige que sea un vehículo.

```python
class Vehiculo:
    def __init__(self, nombre):
        self.nombre = nombre

    def mover(self):
        return "Desplazamiento genérico"

# Entre paréntesis se indica de qué clase se hereda.
class Coche(Vehiculo):
    def __init__(self, nombre, marchas):
        # Se pasa nombre al método de inicialización que sigue en la jerarquía.
        super().__init__(nombre)
        self.marchas = marchas

    def mover(self):
        return f"{self.nombre} circula"

class Barco:
    def mover(self):
        return "El barco navega"

def iniciar(objeto):
    # Se llama al método del objeto concreto, sea un coche o un barco.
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
