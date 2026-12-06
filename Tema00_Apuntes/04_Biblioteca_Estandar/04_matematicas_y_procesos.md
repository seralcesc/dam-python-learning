# Matemáticas, argumentos y procesos

[Índice general](../README.md) · [Índice del bloque](README.md)

Los módulos de la biblioteca estándar se importan según la tarea. Las funciones incorporadas, como `abs()` y `pow()`, no requieren importación.

```python
import math
from statistics import mean
from fractions import Fraction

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
    [sys.executable, "-c", "print(2 + 3)"],
    capture_output=True,
    text=True,
    check=True,
)
print(resultado.stdout.strip(), resultado.returncode)  # 5 0
```

## Puntos clave

- Se pasan ejecutable y argumentos como lista; no hace falta usar un intérprete de comandos.
- `check=True` transforma un código de error en excepción.
- `os.name` identifica la familia del sistema, no su versión.
