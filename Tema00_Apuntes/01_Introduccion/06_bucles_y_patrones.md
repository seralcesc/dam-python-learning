# Bucles y patrones de resolución

[Índice general](../README.md) · [Índice del bloque](README.md)

`for` recorre elementos; `while` repite mientras una condición sea verdadera. En `range(inicio, fin, paso)`, el primer argumento es el número inicial, el segundo marca el límite que no se incluye y el tercero indica cuánto se suma en cada vuelta. Por ejemplo, `range(1, 6, 2)` empieza en `1`, avanza de dos en dos y se detiene antes de `6`.

```python
print(list(range(1, 6, 2)))  # [1, 3, 5]
print(list(range(3, 0, -1)))  # [3, 2, 1]
for indice, letra in enumerate("DAM"):
    print(indice, letra)  # 0 D / 1 A / 2 M
```

## Validación y centinela

```python
# Simulación de entradas para que el ejemplo se ejecute sin teclado.
entradas = iter([-3, 0, 7])
while True:
    numero = next(entradas)
    if numero > 0:
        break
print(numero)  # 7
```

```python
total = 0
for numero in (4, 8, 0, 20):
    if numero == 0:  # Centinela; no se procesa.
        break
    total += numero
print(total)  # 12
```

| Patrón | Estado inicial o criterio |
| --- | --- |
| Contar y sumar | Contador en `0`; acumulador de suma en `0`. |
| Multiplicar | Producto inicial en `1`. |
| Media | Suma dividida entre los datos incluidos; se comprueba que la cantidad no sea cero. |
| Máximo o mínimo | Primer dato válido, no un cero arbitrario. |
| Detectar un caso | Indicador en `False` y cambio al encontrar la condición. |

```python
datos = [-7, -2, -5]
mayor = datos[0]
cantidad = 0
suma = 0
for dato in datos:
    if dato > mayor:
        mayor = dato
    if dato < -3:
        cantidad += 1
        suma += dato
print(mayor, suma / cantidad if cantidad else None)  # -2 -6.0
```

## La condición de salida se comprueba antes de sumar

Un centinela es un valor que marca el final y no forma parte de los datos. Si el centinela vale cero, sumarlo no cambia el total, pero contarlo sí cambia la media.

```python
datos = [4, 8, 0]
print(sum(datos) / len(datos))  # 4.0: incluye el centinela.
validos = datos[:-1]            # Aquí se sabe que termina en 0.
print(sum(validos) / len(validos))  # 6.0: solo cuentan 4 y 8.
```

Si el centinela puede aparecer antes del último dato, se interrumpe el recorrido con `break`, como en el ejemplo anterior.

## Puntos clave

- Para detectar números primos se busca un divisor distinto de 1 y del propio número.
- Para detectar números perfectos se suman los divisores propios.
- En un `while`, la condición debe poder cambiar o existir una salida mediante `break`.
