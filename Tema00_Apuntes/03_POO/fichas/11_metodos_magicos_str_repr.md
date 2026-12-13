# Métodos mágicos: representación con __str__ y __repr__

[Índice de POO](../README.md)

Los métodos especiales o *dunder* tienen doble guion bajo antes y después del nombre. `__str__` y `__repr__` definen cómo representar un objeto con texto.

## Cómo reconocerlo en un ejercicio

«Mostrar la información al imprimir el objeto», «sobrescribir `__str__`» o «dar una representación útil para depuración».

## Cómo hacerlo, paso a paso

1. Escribir `def __str__(self):` y devolver un texto legible.
2. Si se pide información para depurar, definir `def __repr__(self):` con el nombre de la clase y los datos relevantes.
3. Probar `print(objeto)` y `print(repr(objeto))` por separado.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/07_metodos_especiales_y_dunder.py)**: Bloque 3: se comparan las salidas de `str()` y `repr()`.

```python
class Producto:
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return f"Producto: {self.nombre}"

    def __repr__(self):
        return f"Producto({self.nombre!r})"

producto = Producto("Cable")
print(producto)
print(repr(producto))
```

Salida:

```text
Producto: Cable
Producto('Cable')
```

## Qué conviene recordar

Estos métodos devuelven un `str`; no deben limitarse a imprimir. `!r` pide la representación de depuración del valor.

**Clase: `return`; `main.py`: `print()`.** Si un método calcula un valor o prepara un texto, lo devuelve y `main.py` lo muestra. No se debe escribir `return print(...)`: imprime en pantalla, pero devuelve `None`.

## Del enunciado a las dos representaciones

En el **proyecto 32**, se usan sobre la misma celda `str(celda)` para el texto de operario y `repr(celda)` para depuración. `main.py` coloca ambos resultados en la línea de salida. `print(celda)` usa su representación legible; `print(repr(celda))` muestra la de depuración.
