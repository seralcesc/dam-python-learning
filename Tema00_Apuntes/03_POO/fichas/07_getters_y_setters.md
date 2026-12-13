# Getters y setters: leer y validar con @property

[Índice de POO](../README.md)

El getter controla la lectura y el setter controla la asignación. Con `@property`, desde fuera se usa `producto.precio`, sin paréntesis.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Crear un getter y un setter» o «validar antes de asignar» | Definir una propiedad de lectura y escritura si el ejercicio pide `@property`. |
| «Solo lectura» | Definir el getter y no el setter. |
| «Crear get_precio() y set_precio()» | Respetar esos métodos si el enunciado los pide literalmente; no confundirse con la sintaxis de propiedad. |

## Cómo hacerlo, paso a paso

1. Definir el getter: `@property` sobre `def precio(self):`; devolver `self._precio`.
2. Definir el setter: `@precio.setter` sobre `def precio(self, valor):`. Ambos métodos se llaman `precio`; `valor` recibe lo que hay a la derecha de `producto.precio = ...`.
3. Validar antes de guardar en `self._precio`. Para usar la misma comprobación al crear el objeto, escribir `self.precio = precio` en `__init__`.
4. Si la propiedad es de solo lectura, inicializar `self._precio` directamente y omitir `@precio.setter`.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/05_getters_y_setters.py)**: En `Producto`, la asignación del precio pasa por el setter desde `__init__`.

```python
class Producto:
    def __init__(self, codigo, precio):
        self._codigo = codigo
        self.precio = precio  # Se reutiliza el setter.

    @property
    def codigo(self):
        return self._codigo  # Solo lectura: no hay setter para codigo.

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = valor

producto = Producto("A01", 12)
print(producto.codigo, producto.precio)
producto.precio = 15
print(producto.precio)
# producto.precio = -1  # Prueba opcional: ValueError.
# producto.codigo = "B02"  # Prueba opcional: AttributeError.
```

Salida:

```text
A01 12
15
```


## Del enunciado al código: sensor y analizador

En el **proyecto 1**, la ruta de lectura es `sensor_obj.vibracion_rms` → *getter* → `_vibracion_rms`. En una escritura como `sensor.vibracion_rms = 8.4`, el setter recibe `8.4` y solo lo guarda si es válido. Un valor negativo se rechaza; la comparación con `7.1` pertenece al analizador, no al setter.

El proyecto 1 indica guardar el valor inicial directamente en `_vibracion_rms`. La asignación mediante la propiedad que se muestra en esta ficha también valida al construir: se usa cuando se exige esa comprobación inicial.

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| El setter vuelve a llamarse sin parar (`RecursionError`). | Dentro del setter debe escribirse `self._precio = valor`, no `self.precio = valor`. |
| Al leer `producto.precio()` se produce un error. | Una propiedad se lee como atributo: `producto.precio`, sin paréntesis. |
| Valida al cambiar el precio, pero no al crear el producto. | Revisar si `__init__` guarda en `_precio` saltándose el setter. Para validar también al inicio, asignar `self.precio = precio`. |
| Se intenta cambiar `producto.codigo` y Python da `AttributeError`. | `codigo` no tiene setter: se puede leer como `producto.codigo`, pero no se puede asignar por esa propiedad. |
| La asignación no funciona aunque se haya escrito un setter. | Comprobar que el getter, `@precio.setter` y el segundo `def precio(...)` usan el mismo nombre. |

**Comprobación rápida.** Ejecutar primero el ejemplo normal. Después se puede descomentar **una prueba a la vez**, porque el programa se detiene al encontrar el error. El precio negativo se rechaza antes de escribir en `_precio`: no llega a sustituir el `15`.
