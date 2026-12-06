# Bucles y patrones de resolución

[Índice general](../README.md) · [Índice del bloque](README.md)

`for` recorre elementos; `while` repite mientras una condición sea verdadera. En `range(inicio, fin, paso)`, el primer argumento es el número inicial, el segundo marca el límite que no se incluye y el tercero indica cuánto se suma en cada vuelta. Por ejemplo, `range(1, 6, 2)` empieza en `1`, avanza de dos en dos y se detiene antes de `6`.

## Cómo funciona

Un bucle evita repetir a mano la misma instrucción. La sangría indica qué se repite y qué queda fuera. La diferencia es quién decide la siguiente vuelta.

| Caso | Estructura | Cómo termina |
| --- | --- | --- |
| Revisar todas las notas de una lista | `for nota in notas:` | Al acabarse los elementos. |
| Repetir hasta conseguir un dato válido | `while condicion:` | Cuando la condición sea falsa, o al ejecutar `break`. |

En un `for`, la variable situada antes de `in` recibe un elemento distinto en cada vuelta. En un `while`, se suele preparar el estado antes del bucle, comprobarlo al principio y cambiarlo dentro. Sin ese cambio o una salida, el bucle puede no terminar.

```python
print(list(range(1, 6, 2)))  # [1, 3, 5]
print(list(range(3, 0, -1)))  # [3, 2, 1]
# enumerate entrega juntos un índice y un elemento; se separan en estas dos variables.
for indice, letra in enumerate("DAM"):
    print(indice, letra)  # 0 D / 1 A / 2 M
```

## Tabla resumen del bucle for

Se elige la forma según el dato que haga falta **en cada vuelta**. La tabla muestra solo la primera línea del bucle: debajo van las instrucciones con sangría.

```python
frutas = ["pera", "uva"]
precios = [2, 3]
tareas = {"leer": 2, "practicar": 4}
```

| Para… | Primera línea | Qué recibe cada variable |
| --- | --- | --- |
| Recorrer una lista, una tupla o una cadena | `for fruta in frutas:` | `fruta` vale `"pera"` y después `"uva"`. En `for letra in "DAM":`, `letra` vale `"D"`, `"A"` y `"M"`. |
| Repetir 3 veces, contando desde cero | `for i in range(3):` | `i` vale `0`, `1`, `2`. El `3` no se incluye. |
| Contar desde 1 hasta 3 | `for i in range(1, 4):` | `i` vale `1`, `2`, `3`. Se pone `4` como límite para incluir el `3`. |
| Avanzar de dos en dos | `for i in range(1, 6, 2):` | `i` vale `1`, `3`, `5`: inicio `1`, límite excluido `6`, paso `2`. |
| Contar hacia atrás | `for i in range(3, 0, -1):` | `i` vale `3`, `2`, `1`. El paso `-1` resta uno y el `0` no se incluye. |
| Obtener posición y elemento | `for indice, fruta in enumerate(frutas):` | `indice` y `fruta` reciben `0` y `"pera"`; después, `1` y `"uva"`. Con `start=1`, el contador empieza en `1` sin modificar la lista. |
| Recorrer las claves de un diccionario | `for tarea in tareas:` | `tarea` vale `"leer"` y después `"practicar"`. Equivale a recorrer `tareas.keys()`. |
| Recorrer solo los valores de un diccionario | `for horas in tareas.values():` | `horas` vale `2` y después `4`. |
| Obtener la clave y su valor | `for tarea, horas in tareas.items():` | Primero `"leer"` y `2`; después, `"practicar"` y `4`. |
| Recorrer dos listas en paralelo | `for fruta, precio in zip(frutas, precios):` | Primero `"pera"` y `2`; después, `"uva"` y `3`. Si las listas tienen distinta longitud, se detiene al acabarse la más corta. |

**Regla rápida:** para leer valores basta con `for elemento in colección`. `range()` genera números; `enumerate()` añade un contador; `items()` da clave y valor; `zip()` empareja elementos de varias colecciones.

## Seguir un bucle while vuelta a vuelta

La condición se comprueba **antes** de cada vuelta. En el siguiente caso, el contador empieza en `1`. Dentro del bloque se muestra y después se incrementa.

```python
contador = 1

while contador <= 3:
    print(contador)   # 1, 2 y 3 en líneas distintas.
    contador += 1     # Equivale a contador = contador + 1.

print("Fin:", contador)  # Fin: 4; el bucle ya ha terminado.
```

| Valor al evaluar | ¿Se cumple `contador <= 3`? | Qué pasa |
| --- | --- | --- |
| 1 | Sí | Se muestra 1; el contador pasa a 2. |
| 2 | Sí | Se muestra 2; el contador pasa a 3. |
| 3 | Sí | Se muestra 3; el contador pasa a 4. |
| 4 | No | Se salta el bloque y se continúa después del bucle. |

Si el incremento queda fuera de la sangría, la condición seguirá usando el valor inicial y el bucle no avanzará.

## Seguir un bucle for vuelta a vuelta

```python
notas = [6, 8, 10]
suma = 0       # Antes del bucle: todavía no se ha leído ninguna nota.
for nota in notas:
    suma += nota
    print(nota, suma)  # 6 6 / 8 14 / 10 24, en líneas distintas.

print(suma / len(notas))  # 8.0: la media se calcula después de pasar por todas.
```

`nota` es el elemento actual; `suma` guarda el acumulado de todas las vueltas. Si no hay datos, la media no se puede calcular sin comprobar antes la cantidad.

## Qué hacen break y continue

```python
for numero in (3, -1, 5, 0, 7):
    if numero == 0:
        break           # Se sale del bucle entero; no se llega al 7.
    if numero < 0:
        continue        # Se salta solo esta vuelta y se pasa al 5.
    print(numero)       # 3 y 5, en líneas distintas.
```

## Validación y centinela

```python
# Simulación de entradas para que el ejemplo se ejecute sin teclado.
# El iterador simula las respuestas, una detrás de otra.
entradas = iter([-3, 0, 7])
while True:
    # Se obtiene un dato nuevo en cada vuelta; next no vuelve a entregar el anterior.
    numero = next(entradas)
    if numero > 0:
        break
print(numero)  # 7
```

```python
total = 0
for numero in (4, 8, 0, 20):
    # La comprobación va antes de la suma para no procesar el centinela.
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
        # Solo los datos que pasan el filtro cuentan para la media.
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
