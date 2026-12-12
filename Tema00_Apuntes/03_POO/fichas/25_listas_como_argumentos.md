# Listas como argumentos: modificar, reasignar o devolver una copia

[Índice de POO](../README.md) · [Listas de objetos](20_listas_de_objetos.md)

Al llamar a `probar(datos)`, la función recibe la lista que ya existe. Dentro la conoce con el nombre `lista`; fuera se llama `datos`. **Al entrar en la función hay dos nombres, pero una sola lista.**

## 1. Modificar la lista original

```python
def probar(lista):
    lista.append(3)  # Añade un 3 a la lista que ya existe.

datos = [1, 2]
probar(datos)
print(datos)  # [1, 2, 3]
```

El cambio se ve fuera porque `datos` sigue apuntando a la lista a la que se acaba de añadir el `3`. No hace falta devolverla. Lo mismo ocurre con `lista[0] = 9`: si la lista empieza en `[1, 2]`, fuera se verá `[9, 2]`. Los corchetes indican que se cambia una posición de la lista.

## 2. Cambiar solo el nombre dentro de la función

```python
def probar(lista):
    lista = [3]  # Dentro de la función, lista pasa a apuntar a otra lista.

datos = [1, 2]
probar(datos)
print(datos)  # [1, 2]
```

`[3]` es una lista nueva. Solo `lista` pasa a señalarla; `datos` sigue apuntando a `[1, 2]`. Eso es **reasignar**: usar un nombre que ya existía para referirse a otro valor.

## 3. Obtener una lista nueva sin tocar la original

```python
def con_otro_elemento(lista):
    copia = lista.copy()  # Crea otra lista con los mismos elementos.
    copia.append(3)
    return copia

datos = [1, 2]
resultado = con_otro_elemento(datos)
print(datos)      # [1, 2]
print(resultado)  # [1, 2, 3]
```

`return copia` entrega la nueva lista a quien llamó a la función. `resultado = ...` la guarda en un nombre fuera de la función.

## Si la lista contiene objetos

Con una lista de cajas se aplica la misma regla: `lista.append(caja)` añade la caja a la lista original; `lista = [caja]` crea otra lista sin añadir nada a la original.

Con `.copy()` se copia la **lista**, no las cajas que contiene. `copia[0] = otra_caja` sustituye una posición solo en la copia. En cambio, `copia[0].peso = 9` cambia la caja que ambas listas comparten. También pasa con listas anidadas. Véase [ficha 20 · Listas de objetos](20_listas_de_objetos.md).

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Modificar la lista recibida» | Cambiar esa misma lista, por ejemplo con `append()` o `lista[i] = ...`. |
| «Sin modificar la lista original» | Crear otra lista o copiarla antes de cambiarla. Si contiene objetos, comprobar si también deben conservarse intactos. |
| «Devolver una lista» | Usar `return` y guardar el resultado al llamar. Esa frase, por sí sola, no dice si la original puede cambiar. |


## Cómo distinguir qué se pasa en un proyecto

| Firma o llamada | Qué llega al método |
| --- | --- |
| `pale.agregar_caja(caja)` | Una caja. El palé ya tiene su lista: [ficha 20](20_listas_de_objetos.md). |
| `procesar(muestras)`, si `muestras` es una lista | La lista entera. Se decide si se modifica o se devuelve otra, según los casos de esta ficha. |
| P38: el evaluador recibe `sonda_obj` | Llega una sonda. Una función auxiliar podría recibir las muestras, pero no es el parámetro del evaluador que pide el enunciado. |

## Qué cambios se ven fuera de la función

Cada fila parte de una lista `[1, 2]` distinta, recibida como `lista`.

| Dentro de la función | ¿Qué se ve fuera? |
| --- | --- |
| `lista.append(3)` | `[1, 2, 3]`: añade un elemento. |
| `lista[0] = 9` | `[9, 2]`: cambia la primera posición. |
| `lista.append([4, 5])` | `[1, 2, [4, 5]]`: añade la lista entera como un elemento. |
| `lista.extend([4, 5])` | `[1, 2, 4, 5]`: añade los elementos por separado. |
| `lista += [4]` | `[1, 2, 4]`: para una lista, `+=` amplía la original. |
| `lista = lista + [4]` | `[1, 2]`: la suma crea otra lista, que solo queda en el nombre local. |
| `lista[:] = [4]` | `[4]`: `[:]` selecciona todo el contenido de la lista existente y lo reemplaza. |
| `lista = []` | `[1, 2]`: solo el nombre local apunta a la nueva lista vacía. |

## Si algo falla, qué revisar

- **El cambio no se ve fuera:** comprobar si se escribió `lista = ...` cuando el ejercicio pedía modificar la lista original.
- **Aparece `None`:** `append()` y `extend()` cambian la lista, pero no devuelven la lista modificada. Usar `lista.append(x)`, no `lista = lista.append(x)`.
- **Aparece una lista dentro de otra:** `append([4, 5])` añade un solo elemento. Para añadir `4` y `5` por separado se usa `extend([4, 5])`.
- **Cambian los objetos de la original al tocar la copia:** `.copy()` hace otra lista, pero deja los elementos compartidos.

**Comprobación rápida.** Si `datos` vale `[1, 2]`, ¿qué se ve fuera después de `lista[0] = 9`? ¿Y si se escribe `lista = [9]`? En el primer caso, `[9, 2]`; en el segundo, `[1, 2]`.
