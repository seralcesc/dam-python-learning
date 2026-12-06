# Comparaciones, lógica y condicionales

[Índice general](../README.md) · [Índice del bloque](README.md)

Una condición decide qué bloque se ejecuta. En `if / elif / else` se ejecuta como máximo una rama; varios `if` separados pueden ejecutarse en la misma vuelta.

```python
edad = 17
print(edad == 18, edad != 18, edad < 18)  # False True True
print(0 <= edad <= 120, edad >= 18, edad > 0)  # True False True
print(not (edad >= 18), edad < 18 and edad >= 0)  # True True
print(edad < 0 or edad > 120)  # False
```

```python
nota = 8
if nota >= 9:
    resultado = "Sobresaliente"
elif nota >= 5:
    resultado = "Aprobado"
else:
    resultado = "Suspenso"
print(resultado)  # Aprobado
```

```python
inicio, fin, numero = 1, 10, 4
if inicio <= numero <= fin:
    if numero % 2 == 0:
        print("Dentro del intervalo y par")
```

## Puntos clave

- Precedencia lógica: paréntesis, `not`, `and`, `or`.
- Cero, cadenas y colecciones vacías se evalúan como falsos; eso **no** convierte `if edad:` en una comprobación de mayoría de edad.
- Un bisiesto es divisible por 400, o por 4 pero no por 100.
