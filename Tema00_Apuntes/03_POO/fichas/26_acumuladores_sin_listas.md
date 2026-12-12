# 26. Contadores y acumuladores privados sin listas

[Índice general](../../README.md) · [Índice de POO](../README.md)

Si el enunciado dice «sin listas» y solo pide **cuántos elementos se han añadido** y **cuánto suman**, no hace falta guardar los objetos. El **contador** suma uno por cada alta; el **acumulador** suma el valor de cada objeto en el momento del alta.


## Cuándo se puede usar este patrón

La condición **«sin listas»** debe venir del enunciado. Los proyectos 10, 13, 16 y 29 de la guía adjunta sí especifican listas; mostrar solo un número al final no elimina ese requisito.

Si después de añadir una caja de 8 kg su peso cambia a 10 kg, un total recalculado desde la lista lee 10 kg. Un acumulador que registró 8 kg al añadirla conserva 8 kg hasta que haya una operación que ajuste el total.

## Cómo se hace

1. En `__init__`, se inicializan `self.__num_cajas = 0` y `self.__peso_total = 0.0`.
2. En `agregar(self, caja: Caja)`, `caja` es el objeto recibido. Se suma `1` al contador y `caja.peso` al peso total. No se guarda la caja.
3. `__len__` devuelve el contador para que funcione `len(pale)`. Una propiedad de solo lectura permite consultar el peso total.

```python
class Caja:
    def __init__(self, peso: float):
        self.peso = peso


class PaleSinLista:
    def __init__(self):
        self.__num_cajas = 0
        self.__peso_total = 0.0

    def agregar(self, caja: Caja) -> None:
        self.__num_cajas += 1
        self.__peso_total += caja.peso

    def __len__(self) -> int:
        return self.__num_cajas

    @property
    def peso_total(self) -> float:
        return self.__peso_total


pale = PaleSinLista()
print(len(pale), pale.peso_total)  # 0 0.0
pale.agregar(Caja(12.5))
pale.agregar(Caja(8.0))
print(len(pale), pale.peso_total)  # 2 20.5
```

## Si algo falla, qué revisar

| Síntoma | Qué revisar |
|---|---|
| Solo aparece el peso de la última caja. | Usar `+= caja.peso`, no `= caja.peso`. |
| Se vuelve a cero en cada alta. | Inicializar los totales en `__init__`, no en `agregar()`. |
| `len(pale)` no devuelve la cantidad. | `__len__` devuelve el contador, un entero no negativo, no el peso. |
| Se necesita buscar o quitar una caja concreta. | Este patrón solo guarda totales: no conserva las cajas ni refleja cambios posteriores en su peso. |

Relacionado: [Listas de objetos](20_listas_de_objetos.md) y [sobrecarga de operadores y `__len__`](12_sobrecarga_de_operadores.md).
