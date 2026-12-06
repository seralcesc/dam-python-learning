# Un proyecto modular de principio a fin

[Índice general](../README.md) · [Programación modular](README.md)

En este ejemplo, `main.py` recibe datos y presenta el resultado. Los módulos del paquete calculan y formatean, pero no leen del teclado ni imprimen por su cuenta. Así se pueden probar por separado.

```text
demo_tienda/
├── main.py
└── tienda/
    ├── __init__.py
    ├── calculos.py
    └── formato.py
```

**`tienda/calculos.py`** calcula el importe y devuelve un número:

```python
def calcular_total(unidades, precio):
    return unidades * precio
```

**`tienda/formato.py`** convierte ese número en texto:

```python
def formatear_euros(importe):
    return f"{importe:.2f} €"
```

**`tienda/__init__.py`** se deja vacío. Identifica este directorio como paquete regular.

**`main.py`** importa las funciones y coordina las llamadas:

```python
from tienda.calculos import calcular_total
from tienda.formato import formatear_euros

if __name__ == "__main__":
    total = calcular_total(3, 2.50)
    print(formatear_euros(total))  # 7.50 €
```

Los bloques se guardan en archivos distintos. Desde `demo_tienda`, se ejecuta `python main.py`. El valor `3` se asigna a `unidades` y `2.50` a `precio`: la primera función devuelve el número `7.5`, la segunda devuelve el texto `"7.50 €"` y solo `main.py` lo imprime.

- Al ejecutar `main.py` directamente, `__name__` vale `"__main__"` y entra en el bloque. Al importarlo, no entra en ese bloque, aunque las instrucciones de nivel superior fuera de él sí se ejecutan en la primera importación.
- Si no se encuentra el paquete, se comprueba desde qué carpeta se ejecuta el programa y que coincidan los nombres del árbol y del `import`. Un archivo local llamado `datetime.py` o `random.py` también puede ocultar un módulo de la biblioteca estándar.
- `__pycache__` se genera automáticamente. No sustituye a los fuentes ni es necesario copiarlo a otro ordenador.
