# Pasar objetos como argumentos a funciones o métodos

[Índice de POO](../README.md)

Se puede pasar un objeto igual que se pasa un número. La diferencia es que el código que lo recibe puede consultar sus atributos o llamar a sus métodos.

## Cómo reconocerlo en un ejercicio

«El método recibe una batería», «pasar una caja al paletizador» o «calcular usando los datos del objeto».

## Cómo hacerlo, paso a paso

1. Si solo se necesita un valor ya calculado, puede pasarse directamente ese valor.
2. Si la función debe pedirle información al objeto, pasar el objeto entero.
3. Dentro de la función, llamar a la operación necesaria, por ejemplo `bateria.energia_util()`.

## Ejemplo

```python
class Bateria:
    def __init__(self, capacidad):
        self.capacidad = capacidad

    def energia_util(self):
        return self.capacidad * 0.8

def autonomia(energia, consumo):
    return energia / consumo

def autonomia_de_bateria(bateria, consumo):
    return autonomia(bateria.energia_util(), consumo)

bateria = Bateria(20)
print(autonomia(16, 2))  # Dos números.
print(autonomia_de_bateria(bateria, 2))  # Un objeto y un número.
```

Salida:

```text
8.0
8.0
```

## Qué conviene recordar

Pasar un objeto no crea una copia. Si se cambia un atributo del objeto desde la función, el cambio podrá observarse desde fuera. No es lo mismo que colocar `@staticmethod` en una clase.
