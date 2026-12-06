# Diccionarios

[Índice general](../README.md) · [Introducción](README.md) · [Listas](07_listas.md) · [Tuplas](09_tuplas.md)

Un diccionario guarda pares **clave: valor**. Una lista permite buscar por posición; un diccionario permite buscar por una clave elegida, como el nombre de un producto o el código de un sensor.

## Crear, leer y modificar

```python
# Cada nombre es una clave y su cantidad es el valor correspondiente.
stock = {"lápices": 3, "gomas": 2}

print(stock["lápices"])    # 3: se busca la clave "lápices", no una posición.
stock["lápices"] = 5       # La clave ya existe: se sustituye su valor.
stock["cuadernos"] = 4     # La clave no existe: se crea otro par.
print(stock)              # {'lápices': 5, 'gomas': 2, 'cuadernos': 4}
```

Cada clave aparece una sola vez. Volver a escribir la misma clave actualiza su valor. `{}` crea un diccionario vacío.

## Leer una clave que puede faltar

```python
stock = {"lápices": 3}

# El segundo argumento indica qué devolver si no se encuentra la clave.
print(stock.get("lápices", 0))   # 3: la clave existe; el 0 no se usa.
print(stock.get("gomas", 0))     # 0: la clave no existe.
print("gomas" in stock)         # False: get no añadió ninguna entrada.

try:
    print(stock["gomas"])
except KeyError:
    print("Clave no encontrada.")  # Clave no encontrada.
```

- `diccionario[clave]` devuelve el valor o produce `KeyError` si la clave falta.
- `diccionario.get(clave, valor_por_defecto)` devuelve el valor existente o el valor alternativo. Si se omite el segundo argumento, devuelve `None` cuando falta la clave.
- `clave in diccionario` devuelve `True` o `False` y comprueba claves, no valores.

## Recorrer el contenido

```python
stock = {"lápices": 3, "gomas": 2}

for nombre in stock:
    print(nombre)  # Primero lápices; después gomas.

# items entrega una pareja en cada vuelta: primero la clave, después el valor.
for nombre, cantidad in stock.items():
    print(f"{nombre}: {cantidad}")  # lápices: 3 / gomas: 2, en líneas distintas.
```

`keys()` ofrece las claves, `values()` los valores e `items()` las parejas. Los tres se pueden recorrer. Cuando solo interesa la clave, `for nombre in stock` es suficiente.

## Contar apariciones

```python
productos = ["lápices", "gomas", "lápices"]
conteo = {}

for producto in productos:
    anterior = conteo.get(producto, 0)  # 0 la primera vez; el recuento en las siguientes.
    conteo[producto] = anterior + 1     # Guarda el recuento actualizado en esa clave.

print(conteo)  # {'lápices': 2, 'gomas': 1}
```

| Vuelta | Producto | Valor leído | Valor guardado |
| --- | --- | --- | --- |
| 1 | lápices | 0 | 1 |
| 2 | gomas | 0 | 1 |
| 3 | lápices | 1 | 2 |

## Eliminar una entrada

```python
stock = {"lápices": 3, "gomas": 2}

cantidad = stock.pop("gomas")  # Se pasa la clave, no una posición.
print(cantidad, stock)        # 2 {'lápices': 3}
print(stock.pop("gomas", 0))   # 0: valor alternativo, porque la clave ya no está.
```

## Puntos clave

- `stock["gomas"] = 2` guarda un valor asociado a la clave `"gomas"`.
- `get(clave, defecto)` consulta; no cambia el diccionario.
- `pop(clave, defecto)` quita una entrada y devuelve su valor. Sin valor alternativo, una clave inexistente produce `KeyError`.
- El [bucle `for`](06_bucles_y_patrones.md) permite procesar una entrada en cada vuelta.
