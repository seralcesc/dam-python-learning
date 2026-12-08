# Polimorfismo y duck typing: la misma llamada, distintas respuestas

[Índice de POO](../README.md)

El polimorfismo permite usar una misma operación con objetos que responden de forma distinta. Con *duck typing*, lo importante para una llamada es que el objeto ofrezca la operación esperada; no necesita heredar de una clase concreta.

## Cómo reconocerlo en un ejercicio

«Recorrer una colección y llamar al mismo método en todos los elementos» o «cada figura calcula su propia área».

## Cómo hacerlo, paso a paso

1. Identificar la operación común, por ejemplo `mover()`.
2. Definirla en cada clase con el comportamiento que corresponda.
3. En el código que usa los objetos, llamar a `objeto.mover()` sin repetir un `if` por cada clase si no es necesario.

## Ejemplo

```python
class Coche:
    def mover(self):
        return "Circula"

class Barco:
    def mover(self):
        return "Navega"

for vehiculo in [Coche(), Barco()]:
    print(vehiculo.mover())
```

Salida:

```text
Circula
Navega
```

## Qué conviene recordar

Aquí no hace falta una clase base común. Si un objeto no tiene `mover()`, la llamada produce `AttributeError`. Si el ejercicio exige un contrato común, se puede usar una [clase abstracta](18_abstraccion_y_clases_abstractas.md).
