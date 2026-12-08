# Métodos mágicos: sobrecarga de operadores

[Índice de POO](../README.md)

Sobrecargar un operador consiste en decidir qué significa usar, por ejemplo, `==` o `+` con objetos de una clase.

## Cómo reconocerlo en un ejercicio

«Comparar dos productos por código», «ordenar por peso» o «sumar dos monederos con `+`».

## Cómo hacerlo, paso a paso

1. Identificar operador y criterio: `__eq__` para `==`, `__lt__` para `<`, `__gt__` para `>`, `__add__` para `+`, `__sub__` para `-` y `__mul__` para `*`.
2. En `def __add__(self, otro):`, `self` representa el operando izquierdo y `otro`, el derecho.
3. Devolver el resultado indicado en el enunciado. Si el tipo de `otro` no se admite, devolver `NotImplemented`.

## Ejemplo

```python
class Monedero:
    def __init__(self, euros):
        self.euros = euros

    def __add__(self, otro):
        if not isinstance(otro, Monedero):
            return NotImplemented
        return Monedero(self.euros + otro.euros)

    def __eq__(self, otro):
        if not isinstance(otro, Monedero):
            return NotImplemented
        return self.euros == otro.euros

a, b = Monedero(8), Monedero(12)
print((a + b).euros)
print(a == Monedero(8))
```

Salida:

```text
20
True
```

## Qué conviene recordar

`NotImplemented` es un valor especial, no `NotImplementedError`. Significa «este método no admite ese otro operando» y permite que Python pruebe la operación alternativa si existe, por ejemplo `__radd__` en el operando derecho. La suma del ejemplo crea otro monedero; no cambia los operandos.

## Dar longitud a un objeto con `__len__`

Si el enunciado pide que funcione `len(carrito)`, se define `__len__` en la clase. Python llama a este método, que debe devolver un entero no negativo.

```python
class Carrito:
    def __init__(self):
        self._productos = []

    def agregar(self, producto):
        self._productos.append(producto)

    def __len__(self) -> int:
        return len(self._productos)


carrito = Carrito()
print(len(carrito))  # 0
carrito.agregar("Cable")
carrito.agregar("Adaptador")
print(len(carrito))  # 2
```

Si el enunciado no permite listas, `__len__` puede devolver un [contador privado](26_acumuladores_sin_listas.md).
