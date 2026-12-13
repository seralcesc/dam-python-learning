# Composición: un objeto contiene otro («tiene un»)

[Índice de POO](../README.md)

En composición, un objeto guarda una referencia a otro y puede delegarle una operación. Un coche tiene un motor; no es un motor.

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice…                                        | Qué hacer                                                                       |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------- |
| «El robot tiene un servomotor instanciado en su constructor» | Crear el servomotor dentro del `__init__` del robot y guardarlo en un atributo. |
| «El coche debe arrancar usando su motor»                     | Llamar a `self.motor.encender()` desde el método `arrancar()` del coche.        |
| «Mostrar las especificaciones del motor desde `main.py`»     | Acceder al componente y luego a su atributo: `coche.motor.potencia_cv`.         |
| «El coche es un vehículo»                                    | Identificar una posible [herencia](13_herencia_simple.md), no composición.      |

## Cómo hacerlo, paso a paso

1. **Separar la pieza y el contenedor.** `Motor` guarda su modelo y potencia. `Coche` guarda su marca y su motor; no hereda de `Motor`.
2. **Importar la pieza donde se construye.** `coche.py` importa `Motor`, porque el constructor del coche es el que lo necesita. Véase [paquetes e imports](27_paquetes_e_imports.md).
3. **Pasar a la pieza solo sus datos.** Al llamar a `Coche("Toyota", "Hybrid-2.0", 140)`, `"Toyota"` se guarda en `self.marca`; los otros dos valores pasan a `Motor(modelo_motor, potencia_cv)`. El objeto creado se guarda en `self.motor`.
4. **Usar el objeto guardado.** `arrancar()` le pide a ese mismo motor que se encienda y devuelve el resultado. En este ejercicio, `main.py` solo importa y crea `Coche`: no necesita crear otro motor.

## Ejemplo completo en tres archivos

**[Ejemplo ejecutable](../ejemplos/06_composicion_y_listas_de_objetos.py)**: Variante con varios componentes: el palé guarda cajas ya creadas, en lugar de construir una pieza en su `__init__`.

```text
ejemplo_composicion/
├── main.py
├── componentes/
│   ├── __init__.py  (vacío)
│   └── motor.py
└── vehiculos/
    ├── __init__.py  (vacío)
    └── coche.py
```

### 1. `componentes/motor.py`: la pieza

```python
class Motor:
    def __init__(self, modelo: str, potencia_cv: int):
        self.modelo = modelo
        self.potencia_cv = potencia_cv

    def encender(self) -> str:
        return f"Motor {self.modelo} encendido"
```

### 2. `vehiculos/coche.py`: el contenedor

```python
from componentes.motor import Motor


class Coche:
    def __init__(self, marca: str, modelo_motor: str, potencia_cv: int):
        self.marca = marca
        self.motor = Motor(modelo_motor, potencia_cv)

    def arrancar(self) -> str:
        return self.motor.encender()
```

### 3. `main.py`: crear el coche y usar su motor

```python
from vehiculos.coche import Coche


coche = Coche("Toyota", "Hybrid-2.0", 140)
print(f"{coche.marca} | Motor: {coche.motor.modelo} ({coche.motor.potencia_cv} CV)")
print(coche.arrancar())
```

Desde `ejemplo_composicion/`, ejecutar `python3 main.py`.

```text
Toyota | Motor: Hybrid-2.0 (140 CV)
Motor Hybrid-2.0 encendido
```

**Cómo se lee:** `coche.motor` es el objeto `Motor` completo; `coche.motor.modelo` es solo su modelo. `coche.arrancar()` entra en el método de `Coche`, que llama a `self.motor.encender()` y devuelve el texto que imprime `main.py`.


## Del enunciado al código: servomotor y evaluador

| Pista del enunciado | Dónde queda la pieza |
| --- | --- |
| P33: el robot instancia el servomotor en su constructor. | `RobotIndustrialTwin` crea y guarda `self.servo_principal`; `main.py` accede al par con `robot.servo_principal.torque_nm`. |
| P37: el evaluador recibe un `FactorOEE` en su método. | El evaluador lee los factores para calcular. La firma no pide guardar el objeto, aunque el título incluya «composición». |

La pregunta útil es quién crea el objeto y si debe conservarse después de la llamada. Para el segundo caso, véase [objetos como argumentos](23_objetos_como_argumentos.md).

## Si algo falla, qué revisar

| Lo que ocurre                                      | Qué revisar                                                                                                                                                               |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ModuleNotFoundError` al ejecutar.                 | Ejecutar `main.py` desde la carpeta que contiene `componentes/` y `vehiculos/`, no ejecutar `coche.py` directamente. Comprobar que los nombres coinciden con los imports. |
| `coche.modelo` no existe.                          | `modelo` pertenece al motor: se consulta con `coche.motor.modelo`.                                                                                                        |
| `coche.motor` no existe después de crear el coche. | Comprobar que el constructor guarda la pieza en `self.motor`, no solo en una variable local `motor`.                                                                      |
| Cada arranque crea un motor nuevo.                 | `Motor(...).encender()` crea otra pieza. Para usar la que ya tiene el coche, llamar a `self.motor.encender()`.                                                            |
| Aparece `class Coche(Motor)`.                      | «El coche tiene un motor» se expresa con un atributo, no con herencia.                                                                                                    |

## Variante: si el componente llega ya creado

En el patrón anterior el coche construye su propio motor (`self.motor = Motor(...)`). Si el enunciado pide **recibir un motor ya creado y guardarlo**, se usa `self.motor = motor`. En ese caso, sí puede tocar crear el motor por separado en `main.py`. Si el método solo recibe una batería para leer sus datos y no la guarda, es [colaboración puntual](23_objetos_como_argumentos.md).

**Comprobación rápida.** Si el enunciado dice «tiene varios», consultar [listas de objetos](20_listas_de_objetos.md).
