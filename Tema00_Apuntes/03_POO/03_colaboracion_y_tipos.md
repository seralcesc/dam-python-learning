# Colaboración, tipos y organización

[Índice general](../README.md) · [Índice del bloque](README.md)

Un objeto puede recibir un dato suelto o colaborar con otro objeto. Un dato basta para un cálculo puntual; un objeto tiene sentido si interesa su información o su comportamiento como conjunto.

## Cómo funciona

Para calcular una autonomía basta con energía disponible y consumo. La duda es **qué se pasa a la función**:

- En `autonomia(16, 2)` se pasan dos números: el primero es la energía y el segundo, el consumo por unidad de distancia.
- En `Estimador().calcular(bateria, 2)` se pasa la batería completa. El método puede llamar a `bateria.energia_util()` para obtener un dato que el propio objeto sabe calcular.
- La anotación `bateria: Bateria` describe el tipo esperado; `-> float` describe el tipo de retorno. Son indicaciones para quien lee el código y para las herramientas de análisis, no conversiones automáticas.

```python
class Bateria:
    def __init__(self, capacidad: float) -> None:
        self.capacidad = capacidad

    # La batería calcula la parte utilizable a partir de su propia capacidad.
    def energia_util(self) -> float:
        return self.capacidad * 0.8

def autonomia(energia: float, consumo: float) -> float:
    # La función recibe números; no necesita conocer la clase Bateria.
    return energia / consumo

class Estimador:
    def calcular(self, bateria: Bateria, consumo: float) -> float:
        # Primero se consulta el objeto y después se pasan dos números a autonomia.
        return autonomia(bateria.energia_util(), consumo)

bateria = Bateria(20)
print(autonomia(16, 2))                  # 8.0; se pasa un número.
print(Estimador().calcular(bateria, 2))  # 8.0; se pasa el objeto.
```

## Puntos clave

- Las anotaciones de tipo documentan la intención; por sí solas no impiden pasar otro tipo al ejecutar.
- En un proyecto con `modelos/` y `servicios/`, el modelo representa el estado, el servicio resuelve la operación y `main.py` prepara entradas y presenta la salida.
- La lectura interactiva y los argumentos de terminal pueden compartir el mismo servicio; véase [sys.argv](../04_Biblioteca_Estandar/04_matematicas_y_procesos.md#argumentos-y-procesos).
