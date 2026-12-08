# Métodos estáticos: @staticmethod

[Índice de POO](../README.md)

Un método estático vive dentro de una clase, pero Python no le pasa automáticamente ni la instancia (`self`) ni la clase (`cls`).

## Cómo reconocerlo en un ejercicio

«Validar un dato sin crear ningún objeto» o «añadir un método que no use ni los atributos de la instancia ni los de la clase».

## Cómo hacerlo, paso a paso

1. Comprobar si basta con los argumentos recibidos.
2. Colocar `@staticmethod` encima de `def nombre(argumentos):` dentro de la clase.
3. Llamarlo, por ejemplo, con `Producto.existencias_validas(3)`.

## Ejemplo

```python
class Producto:
    @staticmethod
    def existencias_validas(unidades):
        return unidades >= 0

print(Producto.existencias_validas(3))
print(Producto.existencias_validas(-1))
```

Salida:

```text
True
False
```

## Qué conviene recordar

Un método con `self` sigue siendo de instancia aunque no lo utilice. Una función definida fuera de la clase tampoco es un método estático.
