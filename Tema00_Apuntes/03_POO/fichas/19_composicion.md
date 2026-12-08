# Composición: un objeto contiene otro («tiene un»)

[Índice de POO](../README.md)

En composición, un objeto guarda una referencia a otro y puede delegarle una operación. Un coche tiene un motor; no es un motor.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «El coche tiene un motor» | Guardar un objeto componente en un atributo. |
| «El coche es un vehículo» | Identificar una posible [herencia](13_herencia_simple.md), no composición. |
| «El coche debe arrancar usando su motor» | Delegar llamando al método del motor que ya está guardado. |

## Cómo hacerlo, paso a paso

1. Separar el contenedor (Coche) de su componente (Motor).
2. Guardar el componente en el constructor: `self.motor = Motor()` o `self.motor = motor` si se recibe ya creado.
3. Desde el coche, delegar con `self.motor.encender()`.

## Ejemplo

```python
class Motor:
    def encender(self):
        return "Motor encendido"

class Coche:
    def __init__(self):
        self.motor = Motor()

    def arrancar(self):
        return self.motor.encender()

print(Coche().arrancar())
```

Salida:

```text
Motor encendido
```

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Cada arranque usa un motor nuevo. | Comprobar si se escribe `Motor().encender()`; para usar el motor del coche, llamar a `self.motor.encender()`. |
| La relación está escrita como `class Coche(Motor)`. | Leerlo en voz alta. «Coche es un motor» no describe el caso; aquí se guarda un motor como atributo. |
| No está claro si una función compone con el objeto que recibe. | Si solo se usa el objeto durante la llamada y no se guarda, basta con [pasarlo como argumento](23_objetos_como_argumentos.md). |

**Composición estricta:** el componente forma parte del objeto y queda guardado como atributo, por ejemplo `self.motor = Motor()` en `__init__`. **Colaboración puntual:** un método como `calcular(bateria)` o `agregar(caja)` usa el objeto recibido para leer sus datos, pero no conserva la referencia. Recibir un parámetro no determina la relación: importa si se guarda y si forma parte del objeto.

**Comprobación rápida.** Si el enunciado dice «tiene varios», consultar [listas de objetos](20_listas_de_objetos.md).
