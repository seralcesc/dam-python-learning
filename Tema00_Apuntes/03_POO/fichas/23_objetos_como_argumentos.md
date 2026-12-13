# Pasar objetos como argumentos a funciones o métodos

[Índice de POO](../README.md)

Se puede pasar un objeto igual que se pasa un número. La diferencia es que el código que lo recibe puede consultar sus atributos o llamar a sus métodos.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Recibe un objeto Bateria y consulta su energía» | Pasar `bateria` y llamar a su método dentro. |
| «Recibe la energía disponible y el consumo» | Si el cálculo solo necesita números, pasar esos valores. |
| «Recibe una caja, la guarda y después la usa» | Además de pasar un objeto, el contenedor mantiene la referencia: consultar [listas de objetos](20_listas_de_objetos.md). |

## Cómo hacerlo, paso a paso

1. Leer qué dice la firma o el enunciado que entra: un dato concreto o toda una instancia.
2. Si se necesita el objeto, pasarlo sin paréntesis: `autonomia_de_bateria(bateria, 2)`.
3. Dentro de la función, obtener el dato mediante `bateria.energia_util()` y pasarlo al cálculo.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/06_composicion_y_listas_de_objetos.py)**: En `agregar_caja(caja_obj)`, el objeto recibido se guarda para usarlo más adelante. Es el caso de guardar, no el de solo consultar.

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

class Estimador:
    def calcular(self, bateria: Bateria, consumo: float) -> float:
        return autonomia_de_bateria(bateria, consumo)

bateria = Bateria(20)
print(autonomia(16, 2))  # Dos números.
print(autonomia_de_bateria(bateria, 2))  # Un objeto y un número.
estimador = Estimador()
print(estimador.calcular(bateria, 2))  # El método también recibe el objeto.
```

Salida:

```text
8.0
8.0
8.0
```

En `calcular(self, bateria: Bateria, consumo: float)`, `self` es el **estimador sobre el que se llama al método** y `bateria` es **el otro objeto, que se pasa como argumento**. `bateria: Bateria` es un [type hint](24_type_hints.md), no una conversión.


## Del enunciado al código: pasar un dato, usar un objeto o guardarlo

| Qué se pide realmente | Qué se pasa y qué se conserva |
| --- | --- |
| Proyecto 3: estimar la distancia a partir de un porcentaje. | Se pasa el número: `calculador.estimar_distancia_m(robot.bateria_pct)`. |
| Proyecto 37: calcular el OEE con un `FactorOEE`. | Se pasa el objeto: `evaluador.calcular_oee_porcentaje(factor)`. Se leen sus datos, sin guardarlo como atributo. |
| Proyecto 13: añadir una caja al palé. | Se pasa el objeto: `pale.agregar_caja(caja)`. El palé conserva la caja en su lista. Véase [lista de objetos](20_listas_de_objetos.md). |

En `pale.agregar_caja(caja)`, `self` representa el palé y `caja_obj` recibe la caja creada en `main.py`. El nombre del parámetro puede ser distinto del nombre usado al llamar.

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Falla la llamada a `bateria.energia_util()` porque se recibió un número. | Revisar el argumento: si la función pide un objeto, no pasar `bateria.energia_util()` en su lugar. |
| El dato se ha cambiado también fuera de la función. | Pasar un objeto no lo copia: una asignación a su atributo puede observarse desde fuera. |
| Se confunde pasar un objeto con declarar un método estático. | Pasar objetos es una decisión sobre los argumentos. `@staticmethod` decide si hay un `self` o `cls` automático. |

**Composición estricta:** el componente forma parte del objeto y queda guardado como atributo, por ejemplo `self.motor = Motor()` en `__init__`. **Colaboración puntual:** un método como `calcular(bateria)` usa el objeto recibido para leer sus datos, pero no conserva la referencia. Recibir un parámetro no determina la relación: importa si se guarda y si forma parte del objeto.

**Comprobación rápida.** Comprobar que las tres llamadas dan el mismo resultado. En la primera se pasan dos números; en las otras dos, una batería y un número.
