# Encapsulación: atributos públicos, _internos y __privados

[Índice de POO](../README.md)

Encapsular consiste en ofrecer una forma pública de usar el objeto y mantener sus detalles internos bajo control. Los guiones bajos no dan seguridad frente a accesos intencionados.

## Cómo reconocerlo en un ejercicio

«Proteger el saldo», «evitar que se modifique directamente» o «usar atributos privados».

## Cómo hacerlo, paso a paso

1. Elegir qué interfaz pública necesita el ejercicio: un método, una propiedad o ambos.
2. Usar `_saldo` para indicar uso interno por convención. Si el enunciado exige doble guion bajo, escribir `__saldo`.
3. Validar en los métodos o en una propiedad, no confiar solo en el nombre.

## Ejemplo

```python
class Cuenta:
    def __init__(self, saldo):
        self.__saldo = saldo

    def consultar_saldo(self):
        return self.__saldo

cuenta = Cuenta(20)
print(cuenta.consultar_saldo())
print(hasattr(cuenta, "__saldo"))
print(hasattr(cuenta, "_Cuenta__saldo"))  # Solo demuestra el renombrado.
```

Salida:

```text
20
False
True
```

## Qué conviene recordar

`__saldo` se renombra dentro de la clase (*name mangling*), aproximadamente como `_Cuenta__saldo`. No se recomienda usar ese nombre desde fuera en el código habitual.
