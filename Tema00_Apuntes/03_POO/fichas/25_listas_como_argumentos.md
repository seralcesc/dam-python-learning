# Listas como argumentos: modificar, reasignar o devolver una copia

[Índice de POO](../README.md)

Al pasar una lista, la variable local del parámetro empieza apuntando a la misma lista que el nombre de fuera. El resultado depende de si se toca esa lista o solo se cambia a qué lista apunta el nombre local.

## Cómo reconocerlo en un ejercicio

«Modificar la lista recibida» suele indicar un cambio visible fuera. «Sin modificar la original» pide una lista nueva. «Devolver una lista» pide un `return`: no dice por sí solo si también se puede cambiar la original.

## Cómo hacerlo, paso a paso

1. Identificar el resultado y si la lista original debe cambiar.
2. Para modificarla en el sitio, usar operaciones como `append`, `extend`, `lista[i] = ...` o `lista[:] = ...` según lo pedido.
3. Para conservarla, hacer una copia (`lista.copy()`) o construir una lista nueva y devolverla. Guardar el retorno al llamar: `nueva = funcion(original)`.
4. Probar imprimiendo antes y después tanto la original como el resultado.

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

## Qué conviene recordar

| Dentro de la función | ¿Cambia la lista original? |
| --- | --- |
| `lista.append([4, 5])` | Sí: añade una lista como **un** elemento. |
| `lista.extend([4, 5])` | Sí: añade `4` y `5` por separado. |
| `lista += [4]` | Sí para una lista: amplía la existente. |
| `lista = lista + [4]` | No: crea otra lista y reasigna el nombre local. |
| `lista[:] = [4]` | Sí: reemplaza el contenido de la misma lista. |
| `lista = []` | No: el nombre local pasa a apuntar a otra lista. |

`append()` y `extend()` devuelven `None`; no conviene escribir `lista = lista.append(4)`. Una copia con `.copy()` es **superficial**: protege los cambios en la estructura exterior, pero no duplica las listas anidadas ni los objetos que contiene. [Listas de objetos](20_listas_de_objetos.md).
