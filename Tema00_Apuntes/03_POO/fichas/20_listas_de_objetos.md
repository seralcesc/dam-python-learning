# Listas de objetos: guardar, añadir, consultar y modificar elementos

[Índice de POO](../README.md) · [Listas como argumentos](25_listas_como_argumentos.md)

**Al añadir una caja al palé, se pasa la caja entera, no su peso ni la lista.** El palé guarda las cajas y consulta el peso de cada una cuando se le pide el total.

## Consulta rápida

| Si el enunciado pide… | Qué se hace |
| --- | --- |
| Cada palé empieza vacío | Se crea su lista en `__init__`: `self.__cajas = []`. |
| Añadir una caja | Se llama a `pale.agregar_caja(caja)`; el método guarda el objeto con `self.__cajas.append(caja)`. |
| Calcular el peso total | Se recorre la lista y se suma `caja.peso_kg` de cada caja. |
| Cambiar el peso de una caja | `cajas[i].peso_kg = 10` modifica la caja; `cajas[i] = otra_caja` la sustituye. |

## Ejemplo breve: de la caja al total

**[Ejemplo ejecutable](../ejemplos/06_composicion_y_listas_de_objetos.py)**: En las dos pruebas se guardan objetos completos con `append()` y se suman sus atributos.

```python
class Caja:
    def __init__(self, peso_kg):
        self.peso_kg = peso_kg


class Pale:
    def __init__(self):
        self.__cajas = []

    def agregar_caja(self, caja):
        self.__cajas.append(caja)

    def calcular_peso_total_kg(self):
        total = 0.0
        for caja in self.__cajas:
            total += caja.peso_kg
        return total


pale = Pale()
print(f"{pale.calcular_peso_total_kg():.2f} kg")  # 0.00 kg

caja = Caja(14.5)
pale.agregar_caja(caja)
pale.agregar_caja(Caja(18.2))
print(f"{pale.calcular_peso_total_kg():.2f} kg")  # 32.70 kg
```

En `pale.agregar_caja(caja)`, `self` es el palé y `caja` es el objeto recibido. En el bucle, `caja` representa **una caja distinta en cada vuelta**: primero se suma `14.5` y luego `18.2`. El método devuelve el total; el programa principal lo muestra.

## Del enunciado al código: proyecto 13, paletizado

| Archivo | Qué le corresponde |
| --- | --- |
| `embalaje/caja.py` | `CajaEstandar` guarda el identificador y el peso de **una** caja. |
| `celula/pale.py` | `PalePaletizador` guarda su lista privada `__cajas`. `agregar_caja(caja_obj)` recibe un objeto y lo añade; `calcular_peso_total_kg()` devuelve la suma. |
| `main.py` | Importa ambas clases. Dentro de `ejecutar_aplicacion()` se leen y convierten los datos, se crea el palé y se crea y añade cada caja. Después se imprime el peso total. |

`embalaje/` y `celula/` llevan su propio `__init__.py`. En el módulo del palé se importa `CajaEstandar` si se usa en los *type hints*, por ejemplo `list[CajaEstandar]` para la lista y `caja_obj: CajaEstandar` para el parámetro. El bloque `if __name__ == "__main__":` llama a `ejecutar_aplicacion()`. Véanse [paquetes e imports](27_paquetes_e_imports.md) y la [plantilla de proyecto](../plantilla_de_proyecto.md).

**Prueba de control:** con cajas de `14.5` y `18.2` kg, el total que debe mostrar `main.py` es `32.70 kg`. Un segundo palé recién creado sigue vacío.

## Si algo falla, qué revisar

| Síntoma | Qué se comprueba |
| --- | --- |
| `caja.peso_kg` falla porque el elemento es un número. | Se añadió `caja.peso_kg` en lugar de `caja`. |
| El total solo incluye la última caja. | Se usa `+=`, no `=`, y el acumulador se inicializa antes del bucle. |
| Al asignar `caja = otra_caja` en un bucle no cambia la lista. | Esa asignación cambia el nombre local. Para sustituir un elemento, se escribe `cajas[i] = otra_caja`. |
| Cambia el peso al consultar la variable original después de editar una caja del palé. | `append(caja)` no crea una copia: la variable y la lista se refieren a la misma caja. |

## Otras operaciones, si el ejercicio las pide

- **Quitar:** `pop(i)` quita por posición y devuelve lo quitado; `remove(caja)` quita el primer elemento que compara igual. Antes de acceder por índice, se comprueba el rango que admita el ejercicio.
- **Sumar en una línea:** `sum(caja.peso_kg for caja in self.__cajas)` hace la misma suma del ejemplo.
- **Consultar la colección sin exponer la lista interna:** se puede devolver una tupla o una copia. Así no se puede alterar la estructura original desde fuera, pero las cajas siguen siendo los mismos objetos. Véase [listas como argumentos](25_listas_como_argumentos.md).
