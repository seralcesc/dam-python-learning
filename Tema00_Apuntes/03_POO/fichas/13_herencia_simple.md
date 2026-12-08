# Herencia simple: clases padre e hijas y super()

[Índice de POO](../README.md)

Hay herencia cuando una clase es un tipo más específico de otra. La clase hija puede reutilizar atributos y métodos definidos en la clase padre.

## Cómo reconocerlo en un ejercicio

«Una carretilla es una máquina», «crear una clase base y una derivada» o «reutilizar los atributos comunes». Si una cosa **tiene** otra, comprobar si se pide composición en lugar de herencia.

## Cómo hacerlo, paso a paso

1. Separar lo común (marca y modelo) de lo específico (capacidad).
2. Escribir `class Carretilla(Maquinaria):`. Entre paréntesis va la clase base.
3. En `__init__`, llamar a `super().__init__(marca, modelo)` para inicializar lo común. No se pasa `self` en esa llamada.
4. Después, guardar lo específico con `self.capacidad = capacidad`. Probar que el objeto conserva ambos tipos de datos.

## Ejemplo

```python
class Maquinaria:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def identificar(self):
        return f"{self.marca} {self.modelo}"

class Carretilla(Maquinaria):
    def __init__(self, marca, modelo, capacidad):
        super().__init__(marca, modelo)
        self.capacidad = capacidad

carretilla = Carretilla("Toyota", "8F", 2.5)
print(carretilla.identificar())
print(carretilla.capacidad)
```

Salida:

```text
Toyota 8F
2.5
```

## Qué conviene recordar

Si la clase hija no define `__init__`, puede usar el que hereda. Si lo redefine, el inicializador base no se llama por sí solo. Con herencia múltiple, `super()` sigue el [MRO](15_herencia_multiple_y_mro.md).
