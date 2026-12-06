# Listas

[Índice general](../README.md) · [Introducción](README.md) · [Tuplas](09_tuplas.md)

Una lista guarda varios elementos en orden. Se escribe entre corchetes, `[ ]`, y es **mutable**: se pueden sustituir, añadir o eliminar elementos en la misma lista.

## Cómo funciona

Una lista resulta útil cuando la cantidad de datos puede cambiar, por ejemplo al anotar precios de una compra. El nombre antes del punto permite ver **qué lista** recibe una operación: en `numeros.append(7)`, no se modifica el `7`, se modifica `numeros`.

- Corchetes para elegir: `numeros[1]` intenta leer el segundo elemento.
- Corchetes seguidos de una asignación para sustituir: `numeros[1] = 7` cambia ese elemento sin aumentar la longitud.
- Método para cambiar el tamaño: `numeros.append(7)` añade una nueva posición al final.
- Una posición se cuenta desde cero y debe existir para leerla o sustituirla. En cambio, un valor es el dato almacenado y puede repetirse.

## Crear y acceder

```python
vacia = []
numeros = [10, 20, 30, 40]

print(numeros[0])      # 10: posición inicial.
print(numeros[-1])     # 40: última posición.
print(numeros[1:3])    # [20, 30]: empieza en 1, termina antes de 3.
print(numeros[::2])    # [10, 30]: toma un elemento de cada dos.

# Se sobrescribe solo la posición 1; la lista sigue teniendo cuatro elementos.
numeros[1] = 99
print(numeros)         # [10, 99, 30, 40]
```

En `lista[inicio:fin:paso]`, `inicio` indica desde dónde se empieza, `fin` queda fuera y `paso` indica de cuánto en cuánto se avanza.

## Añadir con append, insert y extend

En `numeros.extend([1, 2])`, `numeros` es la lista que cambia, `extend` es el nombre del método y `[1, 2]` es el **argumento**, es decir, el valor que se le pasa. Aunque esa lista contiene dos números, la llamada recibe **un solo argumento**. El método recorre sus elementos y los añade uno a uno al final de `numeros`.

```python
numeros = [10, 20]
# Se amplía la lista existente con cada elemento del argumento.
numeros.extend([1, 2])
print(numeros)          # [10, 20, 1, 2]

numeros = [10, 20]
# Se añade el argumento entero como un elemento anidado.
numeros.append([1, 2])
print(numeros)          # [10, 20, [1, 2]]: la lista entera es un elemento.

numeros = [10, 20]
numeros.insert(1, 99)   # 1 indica la posición; 99 es el valor nuevo.
print(numeros)          # [10, 99, 20]: el 20 se desplaza, no se sustituye.
```

| Forma general | Qué recibe | Qué cambia |
| --- | --- | --- |
| `lista.append(elemento)` | Un elemento de cualquier tipo. | Lo añade al final como una sola pieza. |
| `lista.insert(indice, elemento)` | La posición y, después, el elemento. | Inserta sin borrar el dato que ya ocupaba esa posición. |
| `lista.extend(elementos)` | Una colección de elementos que se pueda recorrer. | Añade cada elemento al final, en orden. |

Los tres métodos modifican la lista y devuelven `None`. No se asigna `numeros = numeros.extend([1, 2])`, porque se perdería la referencia a la lista en esa variable.

## Borrar por valor no es borrar por posición

`lista.remove(valor)` recibe el valor que se busca y borra su primera aparición. `lista.pop(indice)` recibe una posición y **devuelve** lo que se ha retirado. Si se omite el índice, retira el último elemento.

```python
por_valor = [9, 20, 1]
por_valor.remove(1)          # 1 es el valor que se busca.
print(por_valor)             # [9, 20]

por_indice = [9, 20, 1]
retirado = por_indice.pop(1) # 1 es la posición; el dato ahí es 20.
print(por_indice, retirado)  # [9, 1] 20
print(por_indice.pop())      # 1: se retira el último.
por_indice.clear()          # No recibe argumentos; vacía la lista.
print(por_indice)           # []
```

- `remove(valor)` provoca `ValueError` si no encuentra el valor.
- `pop(indice)` provoca `IndexError` si la posición no existe o la lista está vacía.

## Buscar, ordenar y copiar

```python
datos = [3, 1, 3, 2]
print(datos.index(3))        # 0: primera posición en la que aparece el 3.
print(datos.count(3))        # 2: número de veces que aparece el 3.
print(sorted(datos))        # [1, 2, 3, 3]: crea una lista nueva.
print(datos)                # [3, 1, 3, 2]: la original no cambia.

datos.sort(reverse=True)    # True indica orden descendente; modifica datos.
print(datos)                # [3, 3, 2, 1]
datos.reverse()             # Invierte el orden actual; no ordena por valor.
print(datos)                # [1, 2, 3, 3]

# Crear una copia permite añadir elementos sin cambiar el tamaño de la lista original.
copia = datos.copy()
copia.append(9)
print(datos, copia)         # [1, 2, 3, 3] [1, 2, 3, 3, 9]
```

- `index(valor)` provoca `ValueError` si el valor no aparece; `count(valor)` devuelve `0`.
- `sort()` y `reverse()` cambian la lista original. `sorted(lista)` devuelve una nueva.
- `copy()` crea otra lista, pero comparte los objetos que hay dentro. Si contiene sublistas, estas no se copian.
