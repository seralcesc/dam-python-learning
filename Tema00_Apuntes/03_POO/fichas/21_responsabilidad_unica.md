# Principio de responsabilidad única: repartir el trabajo

[Índice de POO](../README.md)

Una clase debe tener un propósito claro. Conviene separar tareas que cambian por motivos distintos, por ejemplo calcular una factura y notificar al cliente.

## Cómo reconocerlo en un ejercicio

«Separar responsabilidades», «organizar modelos y servicios» o un enunciado donde se pide calcular, guardar y mostrar los resultados.

## Cómo hacerlo, paso a paso

1. Separar las tareas expresadas por los verbos del enunciado: calcular, guardar, pedir datos, mostrar.
2. Mantener el cálculo cerca de los datos que lo necesitan. No mezclarlo con cómo se lee o presenta.
3. Coordinar las clases y presentar la salida desde `main.py` cuando el ejercicio esté organizado en varios archivos.

## Cómo repartirlo en archivos

| Lugar | Responsabilidad |
| --- | --- |
| `modelos/` | Representar los objetos y guardar su estado, por ejemplo una `Factura` y sus datos. |
| `servicios/` | Coordinar una operación que usa uno o varios modelos, si la necesita el ejercicio. |
| `main.py` | Leer y convertir las entradas, crear los objetos, llamar a la operación y presentar el resultado. |

Si se pide entrada por teclado y desde terminal, ambas pueden llamar a la misma operación. No hace falta duplicar la lógica por cambiar cómo llegan los datos. Véase [argumentos de terminal con `sys.argv`](../../04_Biblioteca_Estandar/04_matematicas_y_procesos.md#argumentos-y-procesos).

## Ejemplo

```python
class Factura:
    def __init__(self, base):
        self.base = base

    def calcular_total(self):
        return self.base * 1.21

def formatear(total):
    return f"Total: {total:.2f} €"

factura = Factura(100)
print(formatear(factura.calcular_total()))
```

Salida:

```text
Total: 121.00 €
```

## Qué conviene recordar

**Clase: `return`; `main.py`: `print()`.** Si un método calcula un valor o prepara un texto, lo devuelve y `main.py` lo muestra. No se debe escribir `return print(...)`: imprime en pantalla, pero devuelve `None`.

Separar responsabilidades no obliga a convertir todas las funciones en clases. [Plantilla de proyecto con consola y argumentos](../plantilla_de_proyecto.md).

## Del enunciado al reparto de tareas

En el **proyecto 1** se reparten tres tareas: el sensor guarda y valida su medida, el analizador decide el estado a partir de la medida y `main.py` se encarga de entrada y salida. Se usan los paquetes pedidos por el enunciado; no hace falta crear carpetas adicionales para aplicar la separación.
