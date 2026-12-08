# Sobrescritura de métodos: overriding

[Índice de POO](../README.md)

Sobrescribir significa redefinir en la clase hija un método heredado con el mismo nombre para cambiar o ampliar su comportamiento.

## Cómo reconocerlo en un ejercicio

«Redefinir», «sobrescribir», «personalizar el comportamiento en la clase hija» o «ampliar conservando la acción original».

## Cómo hacerlo, paso a paso

1. Identificar el método de la clase base.
2. Definir el método del mismo nombre en la clase hija, respetando la forma de llamarlo que espera quien lo usa.
3. Si se desea ampliar en vez de reemplazar, llamar a `super().metodo(...)` y usar su resultado.

## Ejemplo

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

## Qué conviene recordar

No confundir **sobrescritura** (redefinir un método heredado) con [sobrecarga de operadores](12_sobrecarga_de_operadores.md) (definir qué hace un símbolo como `+`).
