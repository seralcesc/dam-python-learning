# Herencia múltiple y orden de búsqueda de métodos (MRO)

[Índice de POO](../README.md)

Una clase puede tener varias bases. El *Method Resolution Order* es el orden que Python calcula para buscar métodos y otros atributos en esa jerarquía.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Hereda de dos clases» | Usar dos clases base: `class Hija(BaseA, BaseB):`. |
| «Las bases definen el mismo método» | Comprobar el orden real de resolución con `Hija.mro()`. |

## Cómo hacerlo, paso a paso

1. Identificar las clases base y localizar el método repetido.
2. Consultar `RelojDigital.mro()` antes de suponer qué método se ejecuta.
3. Si hace falta imprimir los nombres, recorrer el resultado y leer `clase.__name__` en cada iteración.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/08_herencia_super_y_mro.py)**: Bloque 4: `__mro__` muestra el orden de búsqueda de métodos.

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

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| El resultado de mro() se ve como objetos de clase en vez de nombres. | `mro()` devuelve clases. Usar `clase.__name__` solo para mostrarlas como texto. |
| Se ejecuta el método de otra base. | Buscar la primera clase del MRO que aporta el método. En una jerarquía compleja no basta con mirar de izquierda a derecha. |
| Se da por hecho que `super()` llama siempre a un padre concreto. | `super()` continúa desde la posición de la clase actual en el MRO. |

**Comprobación rápida.** Predecir qué imprime `mostrar()` y confirmarlo. `clase.__name__` no pregunta si el archivo es el programa principal.
