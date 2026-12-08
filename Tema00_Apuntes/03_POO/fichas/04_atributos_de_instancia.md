# Atributos de instancia: un valor propio por objeto

[Índice de POO](../README.md)

Los atributos de instancia pertenecen a un objeto concreto. Habitualmente se inicializan mediante `self.atributo` dentro de `__init__`.

## Cómo reconocerlo en un ejercicio

«Cada alumno tiene su propia nota» o «cada palé empieza con su propia lista de cajas».

## Cómo hacerlo, paso a paso

1. Identificar qué valores pueden ser diferentes de un objeto a otro.
2. Crear esos atributos con `self`. Si el valor inicial es una lista vacía propia, escribir `self.cajas = []` dentro de `__init__`.
3. Probar con dos objetos y modificar solo uno.

## Ejemplo

```python
class Pale:
    def __init__(self):
        self.cajas = []  # Se crea una lista nueva para cada palé.

a = Pale()
b = Pale()
a.cajas.append("Caja A")
print(a.cajas)
print(b.cajas)
```

Salida:

```text
['Caja A']
[]
```

## Qué conviene recordar

Una lista colocada en el cuerpo de la clase, fuera de `__init__`, puede quedar compartida. También conviene evitar valores por defecto mutables como `def __init__(self, cajas=[])`.
