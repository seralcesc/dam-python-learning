# Listas y tuplas

[Índice general](../README.md) · [Índice del bloque](README.md)

Las listas son mutables. Las tuplas conservan sus posiciones y no permiten sustituir sus elementos.

```python
datos = [10, 20, 30, 40]
print(datos[0], datos[-1], datos[1:3], datos[::2])  # 10 40 [20, 30] [10, 30]
punto = (3, 5)
x, y = punto
print(x, y, (3,))  # 3 5 (3,)
```

## Añadir, insertar y eliminar

```python
datos = [10, 20, 20]
datos.append(30)         # [10, 20, 20, 30]
datos.insert(1, 15)      # [10, 15, 20, 20, 30]
datos.extend([40, 50])   # [10, 15, 20, 20, 30, 40, 50]
datos.remove(20)         # [10, 15, 20, 30, 40, 50]; solo la primera coincidencia.
ultimo = datos.pop()     # 50; lista: [10, 15, 20, 30, 40]
primero = datos.pop(0)   # 10; lista: [15, 20, 30, 40]
datos.clear()            # []
```

## Buscar, ordenar y copiar

```python
datos = [3, 1, 3, 2]
print(datos.index(3), datos.count(3))  # 0 2
print(sorted(datos))                 # [1, 2, 3, 3]; conserva la lista original.
datos.sort(reverse=True)             # [3, 3, 2, 1]
datos.reverse()                      # [1, 2, 3, 3]
copia = datos.copy()
copia.append(9)
print(datos, copia)  # [1, 2, 3, 3] [1, 2, 3, 3, 9]
```

## Puntos clave

- `append([1, 2])` añade una sola sublista.
- `extend([1, 2])` añade dos valores.
- `remove()` e `index()` lanzan `ValueError` si falta el valor.
- `pop()` lanza `IndexError` si el índice no existe.
- La copia de una lista con sublistas es superficial.
- `(3)` es un entero; `(3,)` es una tupla.
