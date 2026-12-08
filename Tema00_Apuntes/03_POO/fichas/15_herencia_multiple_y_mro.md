# Herencia múltiple y orden de búsqueda de métodos (MRO)

[Índice de POO](../README.md)

Una clase puede tener varias bases. El *Method Resolution Order* es el orden que Python calcula para buscar métodos y otros atributos en esa jerarquía.

## Cómo reconocerlo en un ejercicio

«Hereda de dos clases», «dos bases definen el mismo método» o «mostrar el MRO».

## Cómo hacerlo, paso a paso

1. Declarar las bases en orden: `class RelojDigital(Reloj, Calendario):`.
2. Consultar el orden real con `RelojDigital.mro()`.
3. Para imprimir solo los nombres, recorrer la lista de clases y leer `clase.__name__`.

## Ejemplo

```python
class Reloj:
    def mostrar(self):
        return "Hora"

class Calendario:
    def mostrar(self):
        return "Fecha"

class RelojDigital(Reloj, Calendario):
    pass

nombres = []
for clase in RelojDigital.mro():
    nombres.append(clase.__name__)  # Devuelve el nombre de la clase como texto.

print(nombres)
print(RelojDigital().mostrar())
```

Salida:

```text
['RelojDigital', 'Reloj', 'Calendario', 'object']
Hora
```

## Qué conviene recordar

`mro()` devuelve clases, no cadenas. `clase.__name__` no es el `__name__` del archivo ni comprueba si se ejecuta directamente. En jerarquías más complejas, confiar en `mro()`, no en una regla general de recorrer todos los ancestros de izquierda a derecha.
