# Encapsulación: atributos públicos, _internos y __privados

[Índice de POO](../README.md)

Encapsular consiste en ofrecer una forma pública de usar el objeto y mantener sus detalles internos bajo control. Los guiones bajos no dan seguridad frente a accesos intencionados.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «El saldo no se puede cambiar de cualquier manera» | Controlar el cambio mediante un método público o un setter. |
| «Atributo protegido o interno» | Normalmente se usa `_saldo` como convención. |
| «Atributo privado con doble guion bajo» | Usar `__saldo` si el enunciado lo exige. |

## Cómo hacerlo, paso a paso

1. Elegir el nombre donde se guarda el dato: `_saldo` o `__saldo`.
2. Decidir qué puede hacer el resto del programa: consultar, ingresar, retirar o asignar mediante una [propiedad](07_getters_y_setters.md).
3. Aplicar las reglas en esas operaciones públicas antes de guardar el dato. El guion bajo, por sí solo, no valida nada.


## Del enunciado al acceso controlado

En el **proyecto 2**, `__temperatura` guarda el dato dentro del horno. Desde fuera se consulta con `horno.temperatura`; el cambio se solicita con `horno.enfriar(...)`, que aplica la regla del ejercicio. Si el enunciado solo pide getter, no se añade un setter por costumbre. El renombrado interno que se muestra abajo es un detalle de Python, no la interfaz del ejercicio.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/04_encapsulacion.py)**: Se comparan el acceso público, el guion bajo simple y el doble guion bajo.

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

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| El dato admite valores que el enunciado prohíbe. | Revisar si existe una comprobación antes de asignar y si todas las escrituras pasan por ella. |
| `cuenta.__saldo` no se encuentra. | Python renombra `__saldo` dentro de `Cuenta` a `_Cuenta__saldo` (*name mangling*). Usar el método o propiedad pública; el renombrado no es una barrera de seguridad. |
| Hay dudas entre `saldo`, `_saldo` y `__saldo`. | `saldo` puede ser la interfaz pública; `_saldo` o `__saldo`, el dato interno. No son nombres intercambiables. |

Dentro de la clase se puede leer o escribir `self._dato` o `self.__dato` directamente. `@property` ofrece una vía de acceso controlada desde fuera; una escritura directa no ejecuta la validación del setter.

**Comprobación rápida.** Intentar consultar el dato usando solo la interfaz pública, sin acceder a `_saldo` ni a `_Cuenta__saldo`.
