# Atributos de instancia: un valor propio por objeto

[Índice de POO](../README.md)

Los atributos de instancia pertenecen a un objeto concreto. Habitualmente se inicializan mediante `self.atributo` dentro de `__init__`.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Cada palé empieza con sus propias cajas» | La lista pertenece a cada instancia. |
| «Todos comparten un contador o un valor común» | Puede ser un [atributo de clase](05_atributos_de_clase.md), no de instancia. |

## Cómo hacerlo, paso a paso

1. Identificar los datos que cambian de un objeto a otro.
2. Colocar `self.cajas = []` dentro de `__init__`, para crear una lista nueva por objeto.
3. Crear dos objetos y modificar solo uno.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/03_atributos_instancia.py)**: Cambiar `coche_1.color` no cambia el color de `coche_2`.

```python
class Pale:
    def __init__(self):
        self.cajas = []  # Se crea una lista nueva para cada palé.

a = Pale()
b = Pale()
a.cajas.append("Caja A")
print(a.cajas)
print(b.cajas)
```

Salida:

```text
['Caja A']
[]
```

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Al añadir una caja al palé A aparece también en B. | Buscar una lista puesta fuera de `__init__` o un parámetro con valor por defecto `[]`: ambos pueden compartir la misma lista. |
| Dos variables muestran siempre los mismos cambios. | Comprobar si se hizo `b = a`: eso no llama a la clase ni crea un objeto nuevo. |

**Comprobación rápida.** Añadir una caja a A; B debería seguir vacío.

## Del enunciado a un dato por instancia

En el **proyecto 13**, `__cajas` pertenece al palé; el peso pertenece a cada caja. Crear dos palés y añadir una caja al primero permite comprobar que la lista se inicializa por instancia. El segundo conserva su lista vacía. Véase [listas de objetos](20_listas_de_objetos.md).
