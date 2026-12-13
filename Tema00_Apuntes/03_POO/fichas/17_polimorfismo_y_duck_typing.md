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

**[Ejemplo ejecutable](../ejemplos/09_polimorfismo_y_duck_typing.py)**: Bloques 2 y 3: se aplica el mismo método a figuras distintas y se llama a `mover()` en objetos sin una clase base propia en común.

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

## Del enunciado al código: dos alarmas y un bucle

En el **proyecto 26** hay dos clases concretas que comparten `disparar()`. En `ejecutar_aplicacion()` se crea una sirena y una notificación para la zona. Se guardan en la misma lista y el bucle hace una llamada a `alarma.disparar()` por vuelta. Cada objeto decide qué texto devolver.

Dos llamadas escritas por separado pueden producir la misma salida, pero no muestran el recorrido polimórfico que pide ese enunciado. Si el método está declarado como obligatorio, véase [clases abstractas](18_abstraccion_y_clases_abstractas.md).
