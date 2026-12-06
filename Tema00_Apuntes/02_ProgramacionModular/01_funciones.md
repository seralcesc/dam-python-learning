# Funciones

[Índice general](../README.md) · [Índice del bloque](README.md)

Una función agrupa una tarea con nombre. Un **parámetro** es un nombre que aparece en la definición, como `unidades` en `def coste(unidades, precio=2.50)`. Un **argumento** es el valor que se pasa al llamar: en `coste(3)`, el `3` se asigna a `unidades` y `precio` conserva `2.50`. `return` devuelve el resultado al código que llamó a la función.

## Cómo funciona

La definición `def` prepara una tarea, pero su cuerpo no se ejecuta hasta la llamada. En `coste(3, precio=4)`, `3` entra en `unidades` por su posición, mientras que `precio=4` elige su parámetro por nombre. Si falta el argumento opcional, se usa el valor por defecto.

En la validación de piezas, `medida` es el dato real, `nominal` es la medida objetivo y `margen` es la diferencia máxima admitida. `abs(medida - nominal)` mide distancia sin importar si la pieza es mayor o menor; `<=` acepta también el límite.

```python
# La primera línea declara los nombres que podrán usarse dentro de la función.
def coste(unidades, precio=2.50):
    # return entrega el resultado: luego puede guardarse o usarse en otra expresión.
    return unidades * precio

print(coste(3))              # 7.5: valor por defecto.
print(coste(3, precio=4))    # 12: argumento por nombre.
```

```python
def es_pieza_valida(medida, nominal=10.0, margen=0.5):
    # La resta puede ser negativa; abs convierte esa diferencia en una distancia.
    return abs(medida - nominal) <= margen

print(es_pieza_valida(10.5), es_pieza_valida(10.6))  # True False
```

## Mostrar un resultado no permite reutilizarlo

`print()` escribe en pantalla; `return` entrega un valor al código que llamó a la función. Si se necesita seguir calculando, interesa el valor devuelto.

```python
def mostrar_doble(numero):
    print(numero * 2)

def calcular_doble(numero):
    return numero * 2

mostrado = mostrar_doble(4)        # Muestra 8 al llamar.
print(mostrado)                   # None: la función no devuelve el 8.
print(calcular_doble(4) + 1)      # 9: el 8 puede usarse en otro cálculo.
```

## Leer el contrato de una función

Antes de implementarla, se identifica qué argumentos recibe, qué devuelve y qué pasa con los casos límite. Por ejemplo, si el contrato permite un margen de **hasta** 0,5, una diferencia de exactamente 0,5 debe aceptarse.

```python
def dentro_del_margen(medida, objetivo=10, margen=0.5):
    diferencia = abs(medida - objetivo)
    return diferencia <= margen

print(dentro_del_margen(10.5))  # True: justo en el límite.
print(dentro_del_margen(10.6))  # False: se pasa del margen.
```

## Puntos clave

- `print()` muestra información; no sustituye a `return`.
- Sin un retorno explícito, el resultado es `None`.
- Las variables creadas dentro de una función son locales.
- Los parámetros opcionales van después de los obligatorios.
