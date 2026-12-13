# Herencia simple: clases padre e hijas y super()

[Índice de POO](../README.md)

Hay herencia cuando una clase es un tipo más específico de otra. La clase hija puede reutilizar atributos y métodos definidos en la clase padre.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Una carretilla es una máquina» o «crear una clase base y una derivada» | Hay herencia: los datos y métodos comunes van en la base. |
| «Reutilizar el constructor de la clase padre» | Si la hija define su propio `__init__`, llamar a `super().__init__(...)`. |
| «Una máquina tiene un motor» | La relación suele ser de [composición](19_composicion.md), no de herencia. |

## Cómo hacerlo, paso a paso

1. Separar lo común (marca y modelo) de lo específico (capacidad).
2. Declarar `class Carretilla(Maquinaria):`. `Maquinaria` es la clase base.
3. Si la hija añade datos, escribir su `__init__`, pasar solo los argumentos que espera el padre con `super().__init__(marca, modelo)` y guardar `self.capacidad = capacidad`.
4. En la prueba, crear una `Carretilla`, llamar a un método heredado y consultar también su capacidad.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/08_herencia_super_y_mro.py)**: Bloques 1 y 2: se compara un constructor heredado con uno que llama a `super().__init__(...)`.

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


## Del enunciado al código: carretilla en dos paquetes

En el **proyecto 17**, `base_maquinaria/padre.py` declara `Maquinaria`. `logistica/carretilla.py` importa esa clase y declara `CarretillaElevadora(Maquinaria)`. El flujo es:

1. `main.py` crea una carretilla con marca, modelo y capacidad.
2. La hija pasa **marca y modelo** a `super().__init__(...)` y guarda la capacidad en su propio atributo.
3. `main.py` llama al resumen de la carretilla e imprime su retorno.

Se crea una sola instancia. El padre inicializa parte de ella; no se fabrica una segunda máquina.

## Qué conviene recordar

**En `main.py` se crea la instancia hija; no hace falta instanciar la clase padre.** `super().__init__(...)` inicializa los atributos de la base en esa misma instancia. Los métodos heredados ya están disponibles por la herencia; `super()` no los copia.

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| La capacidad existe, pero falta `marca` o `modelo`. | Comprobar que se llamó a `super().__init__` y que ese inicializador guarda esos datos en `self`. |
| Python dice que sobran o faltan argumentos al usar `super()`. | Comparar con la firma del padre sin contar `self`; no pasar `self` explícitamente a `super().__init__(...)`. |
| Se vuelve a escribir en la hija toda la lógica del padre. | Dejar en la base lo común y reservar la hija para lo específico. Si no hace falta un constructor distinto, la hija puede usar el heredado. |

**Comprobación rápida.** Predecir qué inicializador guarda cada atributo. Con varias bases, [super() sigue el MRO](15_herencia_multiple_y_mro.md).
