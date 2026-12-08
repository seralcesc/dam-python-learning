# Abstracción y clases abstractas: ABC y @abstractmethod

[Índice de POO](../README.md)

Abstraer consiste en mostrar lo que se puede hacer sin exigir conocer cómo está implementado. Una clase base abstracta puede fijar operaciones que sus clases hijas concretas deben ofrecer.

## Cómo reconocerlo en un ejercicio

«Crear una clase abstracta», «no se puede instanciar la clase base» u «obligar a cada subclase concreta a implementar el método». Si el enunciado solo dice «hereda de», no se debe asumir que exige `ABC`.

## Cómo hacerlo, paso a paso

1. Importar `ABC` y `abstractmethod` desde `abc`.
2. Declarar `class Figura(ABC):`.
3. Poner `@abstractmethod` justo encima de cada método obligatorio, con su firma, por ejemplo `def area(self):`.
4. Declarar `class Rectangulo(Figura):` e implementar `area()` sin el decorador. Probar con una instancia de la hija.
5. Como comprobación, intentar instanciar la base o una hija que no implemente `area()`: se obtiene `TypeError`.

## Ejemplo

```python
from abc import ABC, abstractmethod

class Figura(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

class Pendiente(Figura):
    pass

print(Rectangulo(4, 3).area())
for clase in (Figura, Pendiente):
    try:
        clase()
    except TypeError:
        print(clase.__name__, "sigue siendo abstracta")
```

Salida:

```text
12
Figura sigue siendo abstracta
Pendiente sigue siendo abstracta
```

## Qué conviene recordar

Heredar de `ABC` por sí solo no impide crear instancias: debe quedar algún método o propiedad abstractos sin implementar. La clase abstracta también puede contener atributos y métodos normales ya implementados.
