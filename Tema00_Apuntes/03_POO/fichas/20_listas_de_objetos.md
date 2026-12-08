# Listas de objetos: guardar, añadir, consultar y modificar elementos

[Índice de POO](../README.md)

Una lista de objetos guarda referencias a instancias. Añadir o quitar elementos cambia la lista; modificar el atributo de un elemento cambia el objeto que ya está dentro.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Cada palé contiene varias cajas» | Crear una lista propia para cada palé. |
| «Añadir una caja» | Guardar la instancia completa con `append(caja)`, no solo `caja.peso`, si luego se necesita el objeto. |
| «Cambiar el peso de una caja» o «sustituir una caja» | Son operaciones distintas: `cajas[i].peso = ...` modifica la caja; `cajas[i] = otra_caja` la reemplaza en esa posición. |

## Cómo hacerlo, paso a paso

1. Crear `self._cajas = []` dentro de `__init__`.
2. Añadir una instancia con `self._cajas.append(caja)`. Para retirarla, usar la operación que indique el criterio del enunciado: por posición (`pop(i)`) o por objeto (`remove(caja)`).
3. Al consultar, recorrer las cajas con `for caja in self._cajas:` y leer `caja.peso`. Si se modifica por índice, comprobar el rango exigido por el ejercicio antes de acceder.
4. Probar la lista vacía, con dos cajas y después de modificar una de ellas.

## Ejemplo

```python
class Caja:
    def __init__(self, peso):
        self.peso = peso

class Pale:
    def __init__(self):
        self._cajas = []

    def agregar(self, caja):
        self._cajas.append(caja)

    def cambiar_peso(self, indice, peso):
        self._cajas[indice].peso = peso

    def peso_total(self):
        return sum(caja.peso for caja in self._cajas)

    @property
    def cajas(self):
        return tuple(self._cajas)  # Permite consultar, sin entregar la lista interna.

pale = Pale()
print(pale.peso_total())  # La suma de un palé vacío es 0.
caja = Caja(8)
pale.agregar(caja)
pale.agregar(Caja(12.5))
print(len(pale.cajas), pale.peso_total())
pale.cambiar_peso(0, 10)
print(pale.peso_total(), pale.cajas[0].peso, caja.peso)
print(len(Pale().cajas))  # Otro palé empieza vacío.
```

Salida:

```text
0
2 20.5
22.5 10 10
0
```

`sum(caja.peso for caja in self._cajas)` recorre la lista, obtiene el peso de cada caja y suma esos números. La propiedad `cajas` devuelve una tupla: desde fuera no se puede añadir, retirar ni sustituir posiciones **en esa tupla**, pero las cajas que contiene siguen siendo las mismas y sus atributos pueden cambiar.

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| `caja.peso` falla porque el elemento es un número. | Comprobar si se añadió `caja.peso` en vez de `caja`. |
| Se cambia el peso y también cambia al consultar la variable original `caja`. | `append(caja)` no crea una copia; la variable y la lista apuntan al mismo objeto. |
| La primera caja no cambia al asignar `caja = otra_caja` en un bucle. | Eso solo reasigna la variable del bucle. Para sustituir una posición de la lista, usar `cajas[i] = otra_caja`. |
| Desde fuera se puede vaciar la lista interna. | Si se quiere proteger la estructura, devolver una tupla o una copia. Las cajas que contiene siguen siendo los mismos objetos. |

**Comprobación rápida.** Predecir si cambia la lista, la caja o solo un nombre local. Para el último caso, [listas como argumentos](25_listas_como_argumentos.md).
