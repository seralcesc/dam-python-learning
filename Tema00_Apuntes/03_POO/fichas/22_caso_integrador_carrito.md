# Caso integrador: carrito con productos

[Índice de POO](../README.md)

Un carrito reúne varios productos y calcula el total. Sirve para aplicar en un mismo ejemplo inicialización, propiedades, composición, listas y representación.

## Cómo reconocerlo en un ejercicio

«Modelar productos y un carrito», «añadir productos» o «calcular el total de la compra».

## Cómo hacerlo, paso a paso

1. Identificar las entidades: `Producto` representa un artículo; `Carrito` mantiene la colección.
2. Validar el precio en `Producto`. Inicializar la lista del carrito en su propio `__init__`.
3. Implementar la operación de añadir y luego calcular el total recorriendo los productos.
4. Probar primero el carrito vacío, luego con dos productos y por último con un precio no válido.

## Ejemplo

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("Precio negativo")
        self._precio = valor

    def __str__(self):
        return f"{self.nombre}: {self.precio:.2f} €"

class Carrito:
    def __init__(self):
        self._productos = []

    def agregar(self, producto):
        self._productos.append(producto)

    def total(self):
        return sum(producto.precio for producto in self._productos)

carrito = Carrito()
print(f"Vacío: {carrito.total():.2f} €")
cable = Producto("Cable", 12.50)
carrito.agregar(cable)
carrito.agregar(Producto("Ratón", 8))
print(cable)
print(f"Total: {carrito.total():.2f} €")
# Producto("Prueba", -1)  # Prueba opcional: Python mostrará ValueError.
```

Salida:

```text
Vacío: 0.00 €
Cable: 12.50 €
Total: 20.50 €
```

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| El total no cambia al agregar un producto. | Comprobar que se añadió el objeto a la lista del carrito y que el total se calcula consultando los precios guardados. |
| Un producto entra con precio negativo. | Comprobar que el constructor usa el setter. La última línea comentada permite probar aisladamente el caso inválido. |

El carrito consulta los precios; no vuelve a validar cómo se guardan. Los `float` simplifican el ejemplo; para importes reales conviene usar una representación decimal adecuada.
