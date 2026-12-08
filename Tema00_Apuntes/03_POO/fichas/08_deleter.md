# Borrado de propiedades: @deleter

[Índice de POO](../README.md)

El *deleter* define qué sucede al usar `del objeto.propiedad`. No es un setter ni borra automáticamente el objeto completo.

## Cómo reconocerlo en un ejercicio

«Interceptar el borrado», «definir qué hace `del`» o «restablecer un valor al borrar la propiedad».

## Cómo hacerlo, paso a paso

1. Definir primero el getter con `@property`.
2. Añadir `@nombre.deleter` sobre un método con el mismo nombre que la propiedad y solo `self`.
3. Decidir qué significa borrar: quitar el atributo interno, restablecerlo o rechazar la operación.

## Ejemplo

```python
class Ficha:
    def __init__(self):
        self._alias = "Visitante"

    @property
    def alias(self):
        return self._alias

    @alias.deleter
    def alias(self):
        self._alias = None  # Aquí borrar significa limpiar el dato.

ficha = Ficha()
print(ficha.alias)
del ficha.alias
print(ficha.alias)
```

Salida:

```text
Visitante
None
```

## Qué conviene recordar

Sin *deleter*, `del ficha.alias` sobre esa propiedad provoca `AttributeError`. Un setter no es necesario para definir un *deleter*.
