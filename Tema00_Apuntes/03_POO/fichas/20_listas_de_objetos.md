# Listas de objetos: guardar, añadir, consultar y modificar elementos

[Índice de POO](../README.md)

Una lista de objetos guarda referencias a instancias. Añadir o quitar elementos cambia la lista; modificar el atributo de un elemento cambia el objeto que ya está dentro.

## Cómo reconocerlo en un ejercicio

«Un palé contiene varias cajas», «añadir una caja», «modificar su peso» o «recorrer las cajas y sumar sus pesos».

## Cómo hacerlo, paso a paso

1. Crear la lista en `__init__`, por ejemplo `self._cajas = []`.
2. Recibir la instancia en `agregar(self, caja)` y añadirla con `self._cajas.append(caja)`.
3. Para cambiar el objeto guardado, asignar al atributo del elemento: `self._cajas[indice].peso = nuevo_peso`.
4. Para reemplazar el objeto entero, asignar a la posición: `self._cajas[indice] = otra_caja`. Para acceder por índice, seguir las validaciones del enunciado.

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

pale = Pale()
caja = Caja(8)
pale.agregar(caja)
pale.agregar(Caja(12.5))
print(pale.peso_total())
pale.cambiar_peso(0, 10)
print(pale.peso_total(), caja.peso)
```

Salida:

```text
20.5
22.5 10
```

## Qué conviene recordar

`append(caja)` no copia la caja: cualquier otro nombre que se refiera a ella verá el peso nuevo. Devolver `tuple(self._cajas)` protege la estructura de la lista, pero no vuelve inmutables sus cajas. [Listas como argumentos](25_listas_como_argumentos.md).
