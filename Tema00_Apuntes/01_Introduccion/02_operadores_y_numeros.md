# Operadores y funciones numéricas

[Índice general](../README.md) · [Índice del bloque](README.md)

Los operadores combinan valores; las funciones incorporadas resuelven operaciones habituales sin importar un módulo.

## Cómo funciona

La operación depende de lo que se quiere obtener. Con 125 segundos, `125 / 60` da los minutos incluyendo su parte decimal. Si se necesitan minutos **completos** y segundos sobrantes, hacen falta dos resultados distintos.

- `125 // 60` devuelve `2`: el cociente redondeado hacia abajo.
- `125 % 60` devuelve `5`: el resto de dividir por 60.
- `divmod(125, 60)` reúne ambos resultados en la tupla `(2, 5)`. El primer argumento es lo que se divide; el segundo, el divisor.

Para aplicar un porcentaje, primero se calcula cuánto representa y después se decide si se suma al importe inicial o se resta.

```python
print(7 + 2, 7 - 2, 7 * 2)  # 9 5 14
# Las tres divisiones se comparan con los mismos valores de entrada.
print(7 / 2, 7 // 2, 7 % 2, 3 ** 2)  # 3.5 3 1 9
print(-7 // 2)  # -4: hacia abajo, no hacia cero.
print("Py" + "thon", "ha" * 3)  # Python hahaha
```

| Caso | Expresión | Resultado |
| --- | --- | --- |
| Valor absoluto | `abs(-5)` | `5` |
| Redondeo numérico | `round(3.146, 2)` | `3.15` |
| Potencia | `pow(3, 2)` | `9` |
| Cociente y resto | `divmod(125, 60)` | `(2, 5)` |
| Suma, máximo y mínimo | `sum([3, 7])`, `max([3, 7])`, `min([3, 7])` | `10`, `7`, `3` |

```python
# El primer resultado va a minutos; el segundo, a segundos.
minutos, segundos = divmod(125, 60)
print(minutos, segundos)  # 2 5
base = 80
# El 10 % de 80 equivale a 80 multiplicado por 10 y dividido entre 100.
recargo = base * 10 / 100
print(recargo, base + recargo)  # 8.0 88.0
```

## Puntos clave

- `=` asigna un valor.
- `+=`, `-=` y operadores similares actualizan un valor.
- `==` compara valores.
- `**`, no `^`, calcula potencias.
- `max()` y `min()` requieren datos o un valor por defecto.
