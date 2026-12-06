# Colaboración, tipos y organización

[Índice general](../README.md) · [Índice del bloque](README.md)

Un objeto puede recibir un dato suelto o colaborar con otro objeto. Un dato basta para un cálculo puntual; un objeto tiene sentido si interesa su información o su comportamiento como conjunto.

```python
class Bateria:
    def __init__(self, capacidad: float) -> None:
        self.capacidad = capacidad

    def energia_util(self) -> float:
        return self.capacidad * 0.8

def autonomia(energia: float, consumo: float) -> float:
    return energia / consumo

class Estimador:
    def calcular(self, bateria: Bateria, consumo: float) -> float:
        return autonomia(bateria.energia_util(), consumo)

bateria = Bateria(20)
print(autonomia(16, 2))                  # 8.0; se pasa un número.
print(Estimador().calcular(bateria, 2))  # 8.0; se pasa el objeto.
```

## Puntos clave

- Las anotaciones de tipo documentan la intención; por sí solas no impiden pasar otro tipo al ejecutar.
- En un proyecto con `modelos/` y `servicios/`, el modelo representa el estado, el servicio resuelve la operación y `main.py` prepara entradas y presenta la salida.
- La lectura interactiva y los argumentos de terminal pueden compartir el mismo servicio; véase [sys.argv](../04_Biblioteca_Estandar/04_matematicas_y_procesos.md#argumentos-y-procesos).
