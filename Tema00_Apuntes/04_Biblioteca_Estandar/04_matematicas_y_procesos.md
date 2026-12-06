# Matemáticas, argumentos y procesos

[Índice general](../README.md) · [Índice del bloque](README.md)

Los módulos de la biblioteca estándar se importan según la tarea. Las funciones incorporadas, como `abs()` y `pow()`, no requieren importación.

## Cómo funciona

Hay dos usos distintos en esta ficha. Las funciones matemáticas reciben valores y devuelven un cálculo: en `math.pow(2, 3)`, `2` es la base y `3`, el exponente; `math.ceil(1.2)` devuelve el entero inmediatamente superior o igual a `1.2`.

Un proceso es otro programa en ejecución. En `subprocess.run([...])`, el primer elemento de la lista indica qué programa se ejecuta y los demás son los argumentos que se le pasan. En el ejemplo, `sys.executable` selecciona el intérprete actual y `-c` le pide ejecutar el texto que viene a continuación.

```python
import math
from statistics import mean
from fractions import Fraction

# La base y el exponente no se pueden intercambiar sin cambiar el resultado.
print(math.pow(2, 3))                     # 8.0
print(math.fabs(-0.4))                     # 0.4
print(math.sqrt(3 ** 2 + 4 ** 2))         # 5.0
print(math.ceil(1.2))                      # 2
print(mean([8, 10, 12]))                   # 10
print(Fraction(1, 3) + Fraction(1, 6))    # 1/2
```

## Argumentos y procesos

`sys.argv[0]` es el nombre del script; a partir de `sys.argv[1]` se reciben los argumentos como texto. Antes de indexar se comprueba la longitud. `sys.exit(0)` indica éxito; un valor distinto de cero indica error al proceso que llamó al programa.

```python
import subprocess
import sys

resultado = subprocess.run(
    # Cada elemento de la lista se pasa por separado al programa.
    [sys.executable, "-c", "print(2 + 3)"],
    # La salida se recoge en el resultado en lugar de escribirla directamente en la terminal.
    capture_output=True,
    # La salida capturada se devuelve como texto.
    text=True,
    # Si el programa falla, se lanza una excepción.
    check=True,
)
print(resultado.stdout.strip(), resultado.returncode)  # 5 0
```

## Retorno de función y código de salida

`return` devuelve un valor a quien llamó a una función. `sys.exit(codigo)` solicita finalizar el programa con un código de salida: por convención, `0` indica éxito. Si se llama a otro programa con `subprocess.run()`, ese código se consulta en `resultado.returncode`; no es el texto que imprimió el subproceso.

## Puntos clave

- Se pasan ejecutable y argumentos como lista; no hace falta usar un intérprete de comandos.
- `check=True` transforma un código de error en excepción.
- `os.name` identifica la familia del sistema, no su versión.
