# Abstracción y clases abstractas: ABC y @abstractmethod

[Índice de POO](../README.md) · [Herencia y super()](13_herencia_simple.md) · [Type hints](24_type_hints.md)

La clase base abstracta fija **qué debe saber hacer** una clase hija concreta; la hija decide **cómo hacerlo**. Por ejemplo, todas las máquinas deben ofrecer `arrancar()`. Esa obligación es el **contrato**.

## Cómo detectarlo en un enunciado

- **Señal directa:** aparece `ClaseBase(ABC)`, `@abstractmethod` o se pide una **clase abstracta**.
- **Pista:** habla de «contrato», «interfaz» o dice que las clases hijas **deben implementar** un método. Conviene comprobar qué mecanismo pide el enunciado: esas palabras no obligan por sí solas a usar `ABC`.
- **No basta:** si solo dice «hereda de» o «reutiliza estos atributos», puede ser [herencia normal](13_herencia_simple.md).

## Cuatro pasos: de la clase base a main.py

### 1. Importar las dos herramientas en el archivo de la clase base

En `maquina_base.py`, importar `ABC` y `abstractmethod` desde `abc`, que viene con Python.

### 2. Definir qué es común y qué es obligatorio

`MaquinaBase(ABC)` indica la herencia. `@abstractmethod` va justo encima del método obligatorio. Aquí `pass` solo deja su cuerpo vacío.

```python
# maquina_base.py
from abc import ABC, abstractmethod


class MaquinaBase(ABC):
    def __init__(self, id_maquina: str):
        self.id_maquina = id_maquina  # Dato común a todas las máquinas.

    @abstractmethod
    def arrancar(self) -> str:
        pass  # La base marca la operación; aquí no la implementa.
```

### 3. Implementar la operación en la clase hija

`TornoCNC` hereda de `MaquinaBase`. `super().__init__(id_maquina)` inicializa el dato común y `self.rpm` guarda el propio del torno. `arrancar()` se implementa **sin** `@abstractmethod`.

```python
# torno_cnc.py
from maquina_base import MaquinaBase


class TornoCNC(MaquinaBase):
    def __init__(self, id_maquina: str, rpm: int):
        super().__init__(id_maquina)
        self.rpm = rpm

    def arrancar(self) -> str:
        return f"Torno {self.id_maquina} girando a {self.rpm} RPM"
```

### 4. Crear un objeto de la hija concreta y probarlo

Con los tres archivos en la misma carpeta, ejecutar `python main.py`.

```python
# main.py
from torno_cnc import TornoCNC


torno = TornoCNC("CNC-01", 3000)
print(torno.arrancar())
```

Salida:

```text
Torno CNC-01 girando a 3000 RPM
```

## Qué comprobar antes de dar el ejercicio por bueno

- **¿Se está creando un objeto de la clase base?** `MaquinaBase("M-01")` da `TypeError`, porque queda un método abstracto. En `main.py` se crea el `TornoCNC`.
- **¿Falta implementar algún método obligatorio?** Si la hija define `arranque` en vez de `arrancar`, o implementa solo uno de dos métodos abstractos, la hija sigue siendo abstracta y tampoco se puede instanciar. Mantener el nombre y los parámetros que pide el contrato: `ABC` no comprueba por sí solo si la firma es compatible ni si el método devuelve el tipo anotado.
- **¿La base necesita datos comunes?** Si el enunciado no pide inicializar ningún dato común, se puede omitir su `__init__`. Si sí lo pide y la hija define el suyo, se llama a `super().__init__(...)` para inicializarlos sin repetir código. Una clase abstracta también puede tener métodos normales.
- **¿Solo se ha escrito `class Base(ABC):`?** Heredar de `ABC` por sí solo no impide crear objetos: debe quedar algún método o propiedad abstractos sin implementar.

## Del enunciado al código: una base con datos o sin ellos

| Enunciado | Qué se define y qué se instancia |
| --- | --- |
| P25, pasarela | El archivo base declara el método abstracto con su parámetro y no exige constructor propio. La hija de otro paquete lo implementa. `main.py` crea la hija y llama a su método. |
| P26, alarmas | La base guarda la zona común. Las dos hijas implementan `disparar()`; `main.py` crea ambas y recorre la lista de alarmas. |

Si no se puede instanciar la hija, se comprueba primero si falta implementar algún método obligatorio o si su nombre no coincide.
