# Type hints: parámetros, listas y retorno

[Índice de POO](../README.md)

Los *type hints* (anotaciones de tipo) indican los tipos esperados a quien lee y a herramientas de análisis. Por sí solas no convierten los valores ni los validan en ejecución.

## Cómo reconocerlo en un ejercicio

«Añadir anotaciones de tipo», «la función recibe una lista de enteros y devuelve un entero» o notas en la firma como `-> float`.

## Cómo hacerlo, paso a paso

1. Escribir `nombre: Tipo` después de cada parámetro que se desee anotar.
2. Para anotar una lista de enteros, usar `list[int]` en Python 3.9 o posterior.
3. Tras los paréntesis, escribir `-> Tipo` para el retorno. Si no se devuelve un resultado útil, usar `-> None`.
4. Si el enunciado exige rechazar valores inválidos, añadir validación explícita: la anotación no sustituye un `if`.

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

## Qué conviene recordar

`numeros: list[int]` describe el parámetro; no convierte una lista de cadenas en una de enteros. `-> float` tampoco convierte el valor devuelto. [Inspección de tipos](16_inspeccion_de_tipos.md).
