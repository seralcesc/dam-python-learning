# Tuplas

[Índice general](../README.md) · [Introducción](README.md) · [Listas](07_listas.md)

Una tupla guarda varios elementos en orden. Suele escribirse entre paréntesis, `( )`, y es **inmutable**: una vez creada no se pueden añadir, eliminar ni sustituir sus elementos.

## Cómo funciona

Una tupla sirve para agrupar valores que forman una unidad fija, por ejemplo dos coordenadas. El acceso por índice se parece al de una lista, pero el resultado no admite cambios de posición.

| Necesidad | Lista | Tupla |
| --- | --- | --- |
| Guardar dos valores | `[3, 5]` | `(3, 5)` |
| Guardar uno | `[3]` | `(3,)` |
| Cambiar el primero | `lista[0] = 9` | `tupla[0] = 9` falla. |

El desempaquetado no altera la tupla: crea asignaciones a partir de sus posiciones. En `x, y = punto`, `x` recibe el primer valor y `y`, el segundo.

## Crear una tupla

```python
vacia = ()
punto = (3, 5)
# La coma, y no la cantidad de paréntesis, hace que sea una tupla de un elemento.
un_elemento = (3,)
solo_entero = (3)

print(type(vacia).__name__)         # tuple
print(type(un_elemento).__name__)   # tuple
print(type(solo_entero).__name__)   # int
```

En una tupla de un solo elemento, **la coma** marca la diferencia. Los paréntesis de `(3)` solo agrupan el número.

## Acceder y desempaquetar

```python
registro = ("Sensor A", 18.5, True)

print(registro[0])      # Sensor A: primer elemento.
print(registro[-1])     # True: último elemento.
print(registro[:2])     # ('Sensor A', 18.5): se obtiene otra tupla.

# El orden de la izquierda debe corresponder al de los elementos del registro.
nombre, lectura, activo = registro
print(nombre, lectura, activo)  # Sensor A 18.5 True
```

Desempaquetar asigna cada posición a una variable, en orden. Sin usar `*`, deben coincidir la cantidad de variables y la de elementos.

## Contar, buscar y comprobar

```python
valores = (4, 8, 4)
print(valores.count(4))  # 2: se pasa el valor que se quiere contar.
print(valores.index(8))  # 1: se pasa el valor que se quiere localizar.
print(9 in valores)      # False: comprueba pertenencia sin cambiar la tupla.
```

`count(valor)` devuelve cuántas veces aparece el valor. `index(valor)` devuelve su primera posición y provoca `ValueError` si no existe.

## Qué significa que no se pueda modificar

```python
punto = (3, 5)
try:
    punto[0] = 9       # La posición de la tupla no admite asignación.
except TypeError:
    print("La tupla no admite cambios.")  # La tupla no admite cambios.

# La conversión crea una lista nueva que sí puede modificarse.
editable = list(punto)
editable[0] = 9
nuevo_punto = tuple(editable)
print(punto, nuevo_punto)  # (3, 5) (9, 5)
```

- `list(punto)` crea una lista nueva; `tuple(editable)` vuelve a crear una tupla. No se altera la original.
- Los métodos `append()`, `extend()` y `pop()` son de las listas, no de las tuplas.
- Si una posición de la tupla contiene una lista, puede cambiar el contenido de esa lista, pero no se puede sustituir la lista en la tupla.
- Una tupla resulta útil para un grupo fijo de valores, como unas coordenadas; una lista, para una colección cuyo contenido cambia.
