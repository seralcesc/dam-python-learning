# Composición: un objeto contiene otro («tiene un»)

[Índice de POO](../README.md)

En composición, un objeto guarda una referencia a otro y puede delegarle una operación. Un coche tiene un motor; no es un motor.

## Cómo reconocerlo en un ejercicio

«El coche tiene un motor», «el objeto contiene un componente» o «delegar la operación en el componente».

## Cómo hacerlo, paso a paso

1. Identificar el contenedor y el componente.
2. Guardar el componente en un atributo, creándolo dentro o recibiéndolo según lo que pida el ejercicio.
3. Delegar con `self.motor.encender()`: primero se accede al motor guardado y después se llama a su método.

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

## Qué conviene recordar

Si el enunciado dice «tiene varios», consultar [listas de objetos](20_listas_de_objetos.md). Si solo se recibe un objeto para usarlo en una llamada y no se guarda, es [paso de objetos como argumentos](23_objetos_como_argumentos.md), no necesariamente composición.
