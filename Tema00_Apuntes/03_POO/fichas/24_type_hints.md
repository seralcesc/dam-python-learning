# Type hints: parámetros, listas y retorno

[Índice de POO](../README.md)

Los *type hints* (anotaciones de tipo) indican los tipos esperados a quien lee y a herramientas de análisis. Por sí solos no convierten los valores ni los validan en ejecución.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Recibe una lista de enteros y devuelve un entero» | Escribir `def sumar(numeros: list[int]) -> int:`. |
| «El método recibe un objeto de nuestra clase Bateria» | Escribir `bateria: Bateria`. Véase el método `Estimador.calcular()` en [pasar objetos como argumentos](23_objetos_como_argumentos.md). |
| «Añadir type hints» | Anotar los parámetros y el retorno; no añadir conversiones por defecto. |

## Cómo hacerlo, paso a paso

1. Anotar el parámetro como `nombre: Tipo` y el resultado tras `->`.
2. Usar `list[int]` para una lista de enteros desde Python 3.9. Usar `-> None` si la función no devuelve un resultado útil.
3. Decidir por separado si el enunciado exige validar o convertir datos.

## Ejemplo

```python
def sumar(numeros: list[int]) -> int:
    return sum(numeros)

def media(numeros: list[float]) -> float:
    return sum(numeros) / len(numeros)

print(sumar([2, 4]))
print(media([2.0, 4.0]))
```

Salida:

```text
6
3.0
```

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Se espera que `-> float` convierta el resultado. | La anotación informa; para convertir, se necesita una operación explícita, como `float(...)` cuando corresponda. |
| El programa admite argumentos distintos a los anotados. | Los type hints no validan por sí solos. Si se pide comprobar el tipo durante la ejecución, revisar [inspección de tipos](16_inspeccion_de_tipos.md). |

**Comprobación rápida.** Leer `numeros: list[int]` como «se espera una lista de enteros», no como instrucción de conversión.

## Del enunciado al código: tipos en el palé

En el **proyecto 13**, `CajaEstandar` es un tipo definido en otro módulo. El archivo del palé importa ese nombre con `from embalaje.caja import CajaEstandar`.

| Línea | Qué indica |
| --- | --- |
| `self.__cajas: list[CajaEstandar] = []` | `list[CajaEstandar]` describe los elementos esperados; `[]` crea la lista vacía. |
| `def agregar_caja(self, caja_obj: CajaEstandar) -> None:` | Se recibe **una caja**. El método la guarda y no devuelve un resultado útil. |
| `def calcular_peso_total_kg(self) -> float:` | El resultado esperado es un número decimal. |

El código de entrada convierte el peso con `float(...)` antes de construir la caja; el *type hint* no lo convierte. Si el enunciado exige `typing.List`, se importa `List` desde `typing` y se escribe `List[CajaEstandar]`.
