# Inspección de tipos: isinstance() e issubclass()

[Índice de POO](../README.md)

Estas funciones permiten comprobar en ejecución de qué tipo es un objeto o qué relación de herencia existe entre dos clases.

## Cómo reconocerlo en un ejercicio

«Comprobar si un objeto es un vehículo» o «comprobar si `Coche` deriva de `Vehiculo`».

## Cómo hacerlo, paso a paso

1. Si lo primero es un **objeto**, usar `isinstance(objeto, Clase)`.
2. Si lo primero es una **clase**, usar `issubclass(Clase, ClaseBase)`.
3. Leer el resultado como un booleano: `True` o `False`.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/09_polimorfismo_y_duck_typing.py)**: Bloque 1: se compara una instancia con `isinstance()` y dos clases con `issubclass()`.

```python
class Vehiculo:
    pass

class Coche(Vehiculo):
    pass

coche = Coche()
print(isinstance(coche, Vehiculo))
print(issubclass(Coche, Vehiculo))
print(issubclass(Vehiculo, Coche))
```

Salida:

```text
True
True
False
```

## Qué conviene recordar

Las comprobaciones de esta ficha se hacen en ejecución. No son las [type hints](24_type_hints.md) escritas en la firma.

**Truco visual:** en `isinstance(coche, Vehiculo)`, `coche` es un objeto ya creado y `Vehiculo` es el nombre de la clase, **sin paréntesis**. `Vehiculo()` crearía otro objeto.

## Del enunciado a la comprobación de tipo

En el **proyecto 22**, se instancia `DriverSiemensS7` y se comprueba `isinstance(driver, DriverOPCUA)`. Se importan ambas clases en `main.py`: una se usa para crear el objeto y la otra se nombra en la comprobación. La relación de herencia hace que el resultado sea `True`, sin necesidad de crear un objeto de la base.
