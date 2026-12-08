# Pasar objetos como argumentos a funciones o métodos

[Índice de POO](../README.md)

Se puede pasar un objeto igual que se pasa un número. La diferencia es que el código que lo recibe puede consultar sus atributos o llamar a sus métodos.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Recibe un objeto Bateria y consulta su energía» | Pasar `bateria` y llamar a su método dentro. |
| «Recibe la energía disponible y el consumo» | Si el cálculo solo necesita números, pasar esos valores. |
| «Recibe una caja, la guarda y después la usa» | Además de pasar un objeto, el contenedor mantiene la referencia: consultar [composición](19_composicion.md). |

## Cómo hacerlo, paso a paso

1. Leer qué dice la firma o el enunciado que entra: un dato concreto o toda una instancia.
2. Si se necesita el objeto, pasarlo sin paréntesis: `autonomia_de_bateria(bateria, 2)`.
3. Dentro de la función, obtener el dato mediante `bateria.energia_util()` y pasarlo al cálculo.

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

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Falla la llamada a `bateria.energia_util()` porque se recibió un número. | Revisar el argumento: si la función pide un objeto, no pasar `bateria.energia_util()` en su lugar. |
| El dato se ha cambiado también fuera de la función. | Pasar un objeto no lo copia: una asignación a su atributo puede observarse desde fuera. |
| Se confunde pasar un objeto con declarar un método estático. | Pasar objetos es una decisión sobre los argumentos. `@staticmethod` decide si hay un `self` o `cls` automático. |

**Comprobación rápida.** Comprobar que ambos ejemplos dan el mismo resultado, aunque uno recibe un número y el otro, un objeto.
