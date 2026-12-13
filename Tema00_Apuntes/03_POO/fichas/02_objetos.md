# Objetos: cómo crear y usar una instancia

[Índice de POO](../README.md)

Un objeto o instancia es un ejemplar concreto de una clase. Dos instancias de la misma clase pueden guardar valores distintos.

## Cómo reconocerlo en un ejercicio

«Crear dos objetos», «instanciar un coche» o «llamar al método del objeto y mostrar el resultado».

## Cómo hacerlo, paso a paso

1. Usar `nombre = Clase(argumentos)` para crear una instancia y guardar su referencia.
2. Leer un atributo con `objeto.atributo`. Llamar a un método con `objeto.metodo(...)`.
3. Si se piden dos objetos distintos, llamar a la clase dos veces.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/01_clases_y_objetos.py)**: `toby` y `luna` permiten ver dos objetos distintos creados a partir de la misma clase.

```python
class Coche:
    def __init__(self, marca):
        self.marca = marca

    def mostrar_marca(self):
        return self.marca

primero = Coche("Seat")
segundo = Coche("Audi")
print(primero.mostrar_marca())
print(segundo.marca)
print(primero is segundo)
```

Salida:

```text
Seat
Audi
False
```

## Qué conviene recordar

`otro = primero` no crea una copia: los dos nombres se refieren al mismo objeto.

## Del enunciado a las instancias

En el **proyecto 31**, se construyen dos etiquetas y se pasan ambas al validador. Dos instancias pueden tener el mismo código: `a is b` pregunta si son el mismo objeto; `a == b` compara según el criterio de la clase. Véase [sobrecarga de operadores](12_sobrecarga_de_operadores.md).
