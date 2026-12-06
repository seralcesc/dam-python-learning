# Módulos, paquetes e importaciones

[Índice general](../README.md) · [Índice del bloque](README.md)

Un módulo es un archivo `.py`. Un paquete agrupa módulos; en estos proyectos se identifica mediante `__init__.py`. `main.py` es el punto de entrada, no el lugar donde se concentra toda la lógica.

## Cómo funciona

La separación sirve para que el cálculo siga funcionando aunque cambie la forma de introducir o mostrar los datos.

1. `materiales/calculos.py` define la función y no necesita pedir datos por teclado.
2. `main.py` importa la función y decide qué argumentos pasarle y cómo mostrar el resultado.
3. En `from materiales.calculos import calcular_coste`, `materiales` es el paquete, `calculos` el módulo y `calcular_coste` el nombre concreto que se trae al archivo actual.

`import math` conserva el prefijo del módulo, `from math import sqrt` permite llamar a `sqrt()` directamente y `import math as m` cambia solo el nombre usado en ese archivo.

```text
proyecto/
├── main.py
└── materiales/
    ├── __init__.py
    └── calculos.py
```

**`materiales/calculos.py`**

```python
def calcular_coste(cantidad, precio):
    return cantidad * precio
```

**`main.py`**

```python
# La función se puede usar por su nombre sin anteponer el módulo.
from materiales.calculos import calcular_coste

def main():
    print(calcular_coste(3, 2.5))  # 7.5

# Al ejecutar main.py directamente se cumple la condición; al importarlo, no.
if __name__ == "__main__":
    main()
```

La ejecución se inicia con `python main.py` desde la carpeta del proyecto. La guarda evita que `main()` se ejecute al importar el módulo. Un paquete hermano se importa por su nombre desde el punto de entrada; una importación relativa como `from .calculos import calcular_coste` solo tiene sentido dentro del paquete que contiene `calculos.py`.

```python
import math
from math import sqrt
# El alias acorta el nombre del módulo, pero no cambia su contenido.
import math as m

print(math.sqrt(9), sqrt(9), m.sqrt(9))  # 3.0 3.0 3.0
```

## Puntos clave

- Cada archivo importa los nombres que usa.
- Deben evitarse nombres locales como `math.py` o `random.py` si ocultan módulos de la biblioteca estándar.
- `__pycache__` contiene archivos generados, no material de consulta.
