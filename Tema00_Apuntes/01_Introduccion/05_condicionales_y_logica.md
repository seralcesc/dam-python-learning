# Comparaciones, lógica y condicionales

[Índice general](../README.md) · [Índice del bloque](README.md)

Una condición decide qué bloque se ejecuta. En `if / elif / else` se ejecuta como máximo una rama; varios `if` separados pueden ejecutarse en la misma vuelta.

## Cómo funciona

Una comparación como `nota >= 5` devuelve `True` o `False`. `if` comprueba ese resultado; los dos puntos anuncian el bloque y la sangría marca qué instrucciones pertenecen a la condición.

- `if` abre la comprobación; `elif` se evalúa solo si las ramas anteriores fallaron; `else` se ejecuta si no se cumplió ninguna.
- `and` exige ambas condiciones; `or` exige al menos una; `not` invierte el resultado.
- Un `if` dentro de otro permite comprobar algo solo después de superar la primera condición, por ejemplo, comprobar si un número es par solo cuando está en el intervalo.

```python
edad = 17
print(edad == 18, edad != 18, edad < 18)  # False True True
print(0 <= edad <= 120, edad >= 18, edad > 0)  # True False True
print(not (edad >= 18), edad < 18 and edad >= 0)  # True True
print(edad < 0 or edad > 120)  # False
```

```python
nota = 8
# Con 8, esta primera prueba da False y se pasa al elif.
if nota >= 9:
    resultado = "Sobresaliente"
# Tras encontrar una condición verdadera, se omite el else.
elif nota >= 5:
    resultado = "Aprobado"
else:
    resultado = "Suspenso"
print(resultado)  # Aprobado
```

```python
inicio, fin, numero = 1, 10, 4
# La comprobación interior solo se ejecuta si el número está en el intervalo.
if inicio <= numero <= fin:
    if numero % 2 == 0:
        print("Dentro del intervalo y par")
```

## Por qué importa el orden de las ramas

`if / elif` se detiene en la **primera condición verdadera**. Si dos condiciones pueden cumplirse a la vez, la más específica se comprueba primero.

```python
nota = 9
if nota >= 5:
    print("Aprobado")       # Sale Aprobado: no llega a comprobar el 9.
elif nota >= 9:
    print("Sobresaliente")
```

En la clasificación anterior, el resultado correcto se obtiene colocando `nota >= 9` antes de `nota >= 5`. Dos `if` separados permitirían mostrar ambos mensajes.

## Puntos clave

- Precedencia lógica: paréntesis, `not`, `and`, `or`.
- Cero, cadenas y colecciones vacías se evalúan como falsos; eso **no** convierte `if edad:` en una comprobación de mayoría de edad.
- Un bisiesto es divisible por 400, o por 4 pero no por 100.
