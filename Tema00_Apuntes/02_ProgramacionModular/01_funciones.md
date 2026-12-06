# Funciones

[Índice general](../README.md) · [Índice del bloque](README.md)

Una función agrupa una tarea con nombre. Los parámetros reciben argumentos y `return` entrega el resultado a quien la llama.

```python
def coste(unidades, precio=2.50):
    return unidades * precio

print(coste(3))              # 7.5: valor por defecto.
print(coste(3, precio=4))    # 12: argumento por nombre.
```

```python
def es_pieza_valida(medida, nominal=10.0, margen=0.5):
    return abs(medida - nominal) <= margen

print(es_pieza_valida(10.5), es_pieza_valida(10.6))  # True False
```

## Puntos clave

- `print()` muestra información; no sustituye a `return`.
- Sin un retorno explícito, el resultado es `None`.
- Las variables creadas dentro de una función son locales.
- Los parámetros opcionales van después de los obligatorios.
