# 27. Paquetes e imports: qué importa cada archivo

[Índice general](../../README.md) · [Índice de POO](../README.md)

Si el enunciado separa la clase padre, la hija y el programa principal en carpetas, cada archivo importa **lo que usa directamente**. El orden de trabajo habitual es padre, hija y, por último, `main.py`.

## Estructura mínima

```text
proyecto/
├── main.py
├── paquete_padre/
│   ├── __init__.py
│   └── vehiculo.py
└── paquete_hijo/
    ├── __init__.py
    └── coche.py
```

Los dos `__init__.py` pueden estar vacíos. Los siguientes bloques van en archivos distintos.

### 1. Definir primero el padre: `paquete_padre/vehiculo.py`

```python
class Vehiculo:
    def __init__(self, marca: str):
        self.marca = marca
```

### 2. Importarlo desde la hija: `paquete_hijo/coche.py`

```python
from paquete_padre.vehiculo import Vehiculo


class Coche(Vehiculo):
    def __init__(self, marca: str, plazas: int):
        super().__init__(marca)
        self.plazas = plazas
```

En `from paquete_padre.vehiculo import Vehiculo`, `paquete_padre` es la carpeta, `vehiculo` es el archivo sin `.py` y `Vehiculo` es la clase que contiene.

### 3. Importar la hija en `main.py`

```python
from paquete_hijo.coche import Coche


coche = Coche("Seat", 5)
print(f"{coche.marca}: {coche.plazas} plazas")  # Seat: 5 plazas
```

Desde la carpeta `proyecto/`, se ejecuta `python main.py`. No hace falta importar ni instanciar `Vehiculo` en `main.py` para crear un `Coche`. Se importa también el padre si `main.py` lo usa por su nombre, por ejemplo, en `isinstance(coche, Vehiculo)`.

## Si algo falla, qué revisar

| Síntoma | Qué revisar |
|---|---|
| Python no encuentra el paquete. | Ejecutar `main.py` desde la raíz del proyecto y comprobar los nombres de las carpetas. |
| Python encuentra el módulo, pero no la clase. | Revisar el nombre de la clase y sus mayúsculas; no poner `.py` en el import. |
| Padre e hija se importan mutuamente. | El módulo de la hija importa al padre; el padre no necesita importar a la hija. |

Relacionado: [Herencia simple](13_herencia_simple.md), [inspección de tipos](16_inspeccion_de_tipos.md) y [responsabilidad única](21_responsabilidad_unica.md).

## Del enunciado a los imports: cuatro estructuras

| Relación y proyecto | Qué se importa y dónde |
| --- | --- |
| **Herencia**, P17 | `logistica/carretilla.py` importa `Maquinaria`; `main.py` importa `CarretillaElevadora`. |
| **Composición**, P33 | `robot_twin/ensamblaje.py` importa `ServomotorIndustrial` porque lo crea. `main.py` solo necesita importar `RobotIndustrialTwin` para crear el robot. |
| **Colaboración**, P31 | `validacion_ot/lectura.py` importa `EtiquetaRFID` para anotarla en la firma. `main.py` importa la etiqueta y el validador para crear ambos. |
| **Clases en un mismo archivo**, P26 | Las alarmas están juntas en `sistema_alarmas/emisores.py`; no se importan entre sí. `main.py` importa las clases concretas que usa. |

Si el enunciado exige `ejecutar_aplicacion()`, véase la [plantilla de proyecto](../plantilla_de_proyecto.md).
