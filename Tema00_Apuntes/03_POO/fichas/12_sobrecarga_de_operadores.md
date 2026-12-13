# Métodos mágicos: sobrecarga de operadores

[Índice de POO](../README.md)

Sobrecargar un operador consiste en decidir qué significa usar, por ejemplo, `==`, `>` o `+` con objetos de una clase.

## Cómo reconocerlo en un ejercicio

«Comparar dos productos por código», «comparar la potencia de dos motores con `>`» o «sumar dos cargas con `+`».

## Cómo hacerlo, paso a paso

1. Identificar operador y criterio: `__eq__` para `==`, `__lt__` para `<`, `__gt__` para `>`, `__add__` para `+`, `__sub__` para `-` y `__mul__` para `*`.
2. En `a + b`, `self` representa el monedero de la izquierda (`a`) y `otro` el valor de la derecha (`b`). El *type hint* `object` permite representar cualquier valor recibido; `isinstance()` comprueba si se puede operar con él.
3. Validar el tipo con `isinstance(otro, Monedero)` y devolver `NotImplemented` si no coincide. Después devolver el resultado pedido.

## Cómo usarlos desde otra clase o desde `main.py`

Normalmente no se llama a un método *dunder* directamente, como `a.__eq__(b)`. Se escribe el operador o la función habitual y Python busca el método correspondiente.

| Lo que se escribe | Método que Python usa en estos ejemplos |
| --- | --- |
| `a == b` | `__eq__` |
| `a > b` | `__gt__` |
| `a + b` | `__add__` |
| `len(carrito)` | `__len__` |

Para una misma comparación hay dos caminos:

- **Directo desde `main.py`:** `a == b` → Python llama a `__eq__`.
- **Desde otro método:** `comparador.son_iguales(a, b)` → el método hace `m1 == m2` → Python llama a `__eq__`.

El comparador solo hace falta si el enunciado pide que otra clase se encargue de comparar.

## Ejemplo completo en un solo `main.py`

**[Ejemplo ejecutable](../ejemplos/07_metodos_especiales_y_dunder.py)**: Bloques 4 y 5: se comparan y se operan objetos con `==`, `<`, `>`, `+` y `-`.

El siguiente bloque se puede copiar y ejecutar tal cual. Las dos clases están en el mismo archivo, así que no requieren imports.

```python
class Monedero:
    def __init__(self, euros: float):
        self.euros = euros

    def __add__(self, otro: object):
        if not isinstance(otro, Monedero):
            return NotImplemented
        return Monedero(self.euros + otro.euros)

    def __gt__(self, otro: object):
        if not isinstance(otro, Monedero):
            return NotImplemented
        return self.euros > otro.euros

    def __eq__(self, otro: object):
        if not isinstance(otro, Monedero):
            return NotImplemented
        return self.euros == otro.euros


class ComparadorMonederos:
    def son_iguales(self, m1: Monedero, m2: Monedero) -> bool:
        return m1 == m2  # Aquí se activa __eq__.

    def es_mayor(self, m1: Monedero, m2: Monedero) -> bool:
        return m1 > m2  # Aquí se activa __gt__.


# Uso desde main.py
a = Monedero(8)
b = Monedero(12)
comparador = ComparadorMonederos()

print(a == b)                         # False: comparación directa.
print(comparador.son_iguales(a, b))    # False: comparación a través del método.
print(comparador.es_mayor(b, a))       # True: 12 es mayor que 8.
total = a + b                        # __add__ devuelve otro Monedero.
print(total.euros)                    # 20
```


## Del enunciado al código: qué llamada se escribe

| Enunciado | Qué debe verse desde `main.py` |
| --- | --- |
| P27, comparar potencia | Se construyen dos motores y se llama al comparador; su método usa `motor_a > motor_b`. Un empate devuelve `False`. |
| P28, sumar cargas | Se usa `+`. Conviene identificar qué tipo devuelve `__add__` antes de imprimir el resultado. |
| P29, contar recambios | Se llama a `len(almacen)` desde fuera; `__len__` cuenta los elementos de la lista privada desde dentro. |
| P31, comparar etiquetas | Se pasan ambas etiquetas al validador; el `==` que usa su método compara los códigos mediante `__eq__`. |

Si el modelo y el comparador están en archivos distintos, `main.py` importa las clases que instancia; el comparador importa el tipo del modelo si lo nombra en la firma. Véase [paquetes e imports](27_paquetes_e_imports.md).

## Qué conviene recordar

`NotImplemented` es un valor especial, no `NotImplementedError`. Significa «este método no admite ese otro operando» y permite que Python pruebe la operación alternativa si existe, por ejemplo `__radd__` en el operando derecho. La suma del ejemplo crea otro monedero; no cambia los operandos.

## Dar longitud a un objeto con `__len__`

Si el enunciado pide que funcione `len(carrito)`, se define `__len__` en la clase contenedora. Desde `main.py` o desde otra clase se llama siempre a `len(carrito)`, que devuelve un entero no negativo.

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
