# Sobrescritura de métodos: overriding

[Índice de POO](../README.md)

Sobrescribir significa redefinir en la clase hija un método heredado con el mismo nombre para cambiar o ampliar su comportamiento.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Cambiar el comportamiento heredado» | Redefinir el método del mismo nombre en la clase hija. |
| «Mantener lo que hace el padre y añadir algo» | Llamar a `super().metodo(...)` desde la sobrescritura y aprovechar su resultado. |

## Cómo hacerlo, paso a paso

1. Identificar el método que ya existe en la clase base.
2. Escribir en la hija un método con el mismo nombre y una firma compatible con las llamadas del enunciado.
3. Si se amplía en lugar de reemplazar, guardar o usar el resultado de `super().metodo(...)`.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/08_herencia_super_y_mro.py)**: Bloque 3: `Perro` y `Gato` redefinen `emitir_sonido()`.

```python
class Vehiculo:
    def arrancar(self):
        return "Arranque"

class CocheElectrico(Vehiculo):
    def arrancar(self):
        return super().arrancar() + " silencioso"

print(Vehiculo().arrancar())
print(CocheElectrico().arrancar())
```

Salida:

```text
Arranque
Arranque silencioso
```

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Al usar la hija sigue saliendo el resultado genérico. | Revisar el nombre exacto del método y que el objeto se creó con la clase hija. |
| El resultado de la clase base se pierde. | Si el enunciado pide conservarlo, llamar a `super().metodo(...)` y usar lo que devuelve. |
| Se llama a `self.arrancar()` dentro de `arrancar()` y no termina. | Eso llama otra vez al método de la hija. Para continuar en el método heredado, usar `super().arrancar()`. |

**Comprobación rápida.** Comparar la salida del padre y la hija. La sobrescritura de métodos no es la [sobrecarga de operadores](12_sobrecarga_de_operadores.md).

## Del enunciado al método sobrescrito

En el **proyecto 18**, el método a sobrescribir es `calcular_sueldo()`. La hija amplía el cálculo con el plus; con los datos del enunciado el resultado pasa de 3000 a 3500. Si la base ofrece ese cálculo, `super().calcular_sueldo()` obtiene su resultado; `super().__init__(...)` solo cumple la tarea de inicializar.
