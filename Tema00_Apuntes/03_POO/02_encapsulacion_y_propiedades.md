# Encapsulación y propiedades

[Índice general](../README.md) · [Índice del bloque](README.md)

La encapsulación separa la interfaz pública de los detalles internos. `_atributo` indica uso interno por convención. `__atributo` activa una transformación del nombre; no es una barrera de seguridad.

```python
class Producto:
    def __init__(self, codigo, precio):
        self._codigo = codigo
        self.precio = precio  # Pasa por el mismo setter que una actualización.

    @property
    def codigo(self):
        return self._codigo  # Solo lectura: no hay setter.

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = valor

producto = Producto("A01", 12.5)
print(producto.codigo, producto.precio)  # A01 12.5
producto.precio = 15
print(producto.precio)  # 15

try:
    producto.precio = -1
except ValueError:
    print(producto.precio)  # 15: el valor anterior se conserva.
```

## Por qué el setter guarda en self._precio

Desde fuera, `producto.precio = 15` significa «llamar al setter con 15». El setter valida ese número y lo guarda en `self._precio`. El getter lee el mismo atributo interno.

| Dentro del setter | Qué ocurre |
| --- | --- |
| `self._precio = valor` | Se guarda el dato validado. La llamada termina. |
| `self.precio = valor` | Se vuelve a llamar al mismo setter con el mismo valor. Se repite hasta provocar `RecursionError`. |

En `__init__` sí tiene sentido escribir `self.precio = precio`: así el valor inicial pasa por la misma validación que cualquier actualización.

## Puntos clave

- Una propiedad se lee sin paréntesis.
- Dentro del setter se escribe en `self._precio`; escribir en `self.precio` llamaría al mismo setter de nuevo.
- Una propiedad sin setter rechaza la asignación pública con `AttributeError`.
