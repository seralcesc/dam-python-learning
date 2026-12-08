# Listas como argumentos: modificar, reasignar o devolver una copia

[Índice de POO](../README.md)

Al pasar una lista, la variable local del parámetro empieza apuntando a la misma lista que el nombre de fuera. El resultado depende de si se toca esa lista o solo se cambia a qué lista apunta el nombre local.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Modificar la lista recibida» o «actualizar la lista original» | Cambiar esa misma lista con un método o una asignación a sus posiciones. |
| «Sin modificar la lista original» | Crear otra lista o copiar antes de cambiar. Si contiene objetos o listas anidadas, comprobar qué nivel debe quedar intacto. |
| «Devolver una lista» | Escribir `return` y guardar el resultado al llamar. Esa frase, por sí sola, no indica si la original puede cambiar. |

## Cómo hacerlo, paso a paso

1. Preguntar primero: ¿debe cambiar la original o deben salir dos listas distintas?
2. Para modificarla en el sitio: usar `append`/`extend`, `lista[i] = ...` o `lista[:] = ...`, según lo pedido.
3. Para conservarla: crear o copiar la lista, modificar la nueva y devolverla. Guardar el retorno: `nueva = funcion(original)`.
4. Imprimir la original y el resultado después de cada llamada. Si hay objetos dentro, imprimir su estado también.

## Ejemplo

```python
def modificar(lista):
    lista.append(3)       # Añade un elemento a la lista existente.
    lista[0] = 9          # Cambia la posición 0 de esa misma lista.

def reasignar(lista):
    lista = [99]          # Solo cambia la variable local.

def con_otro_elemento(lista):
    copia = lista.copy()
    copia.append(4)
    return copia

datos = [1, 2]
modificar(datos)
print(datos)
reasignar(datos)
print(datos)
nueva = con_otro_elemento(datos)
print(datos)
print(nueva)
```

Salida:

```text
[9, 2, 3]
[9, 2, 3]
[9, 2, 3]
[9, 2, 3, 4]
```

## Qué cambios se ven fuera de la función

| Dentro de la función | ¿Cambia la lista original? |
| --- | --- |
| `lista.append([4, 5])` | Sí: añade una lista como **un** elemento. |
| `lista.extend([4, 5])` | Sí: añade `4` y `5` por separado. |
| `lista += [4]` | Sí para una lista: amplía la existente. |
| `lista = lista + [4]` | No: crea otra lista y reasigna el nombre local. |
| `lista[:] = [4]` | Sí: reemplaza el contenido de la misma lista. |
| `lista = []` | No: el nombre local pasa a apuntar a otra lista. |

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| El cambio no se ve fuera. | Buscar `lista = ...`: esa asignación cambia el nombre local. Para reemplazar el contenido de la misma lista, usar `lista[:] = ...` si eso pide el enunciado. |
| La variable se queda en `None`. | `append()` y `extend()` cambian la lista y devuelven `None`. Usar `lista.append(x)`, no `lista = lista.append(x)`. |
| Aparece una lista dentro de otra. | `append([4, 5])` añade un solo elemento (la lista); `extend([4, 5])` añade `4` y `5` por separado. |
| La copia cambia también por dentro. | `.copy()` es superficial. Las listas anidadas y los objetos siguen compartidos. Ver [listas de objetos](20_listas_de_objetos.md). |

**Comprobación rápida.** Predecir si cambia la lista original antes de mirar el resultado. Comparar `lista += [4]` con `lista = lista + [4]`: para listas, la primera amplía la existente y la segunda reasigna el nombre local.
