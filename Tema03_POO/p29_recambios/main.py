# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       10/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 29: Inventario de Recambios OT (__len__)
# Descripción: 2 Paquetes: componentes_ot / almacenes
#
# Sobrescribir __len__ en la clase contenedora para consultar el número
# de recambios con la función len().
#
# ============================================================

import sys

from almacenes.inventario_ot import AlmacenRecambios
from componentes_ot.pieza import RecambioIndustrial


def ejecutar_aplicacion():
    print("=== INVENTARIO DE RECAMBIOS INDUSTRIALES ===")
    if len(sys.argv) == 4:
        nombre_1 = sys.argv[1]
        nombre_2 = sys.argv[2]
        nombre_3 = sys.argv[3]
    else:
        nombre_1 = input("Recambio 1: ")
        nombre_2 = input("Recambio 2: ")
        nombre_3 = input("Recambio 3: ")

    print("-------------------------------------------")

    pieza1 = RecambioIndustrial(nombre_1)
    pieza2 = RecambioIndustrial(nombre_2)
    pieza3 = RecambioIndustrial(nombre_3)

    almacen = AlmacenRecambios()

    almacen.agregar_recambio(pieza1)
    almacen.agregar_recambio(pieza2)
    almacen.agregar_recambio(pieza3)

    total = len(almacen)

    print(
        f"🏭 Piezas de repuesto registradas en AlmacenRecambios: {total} unidades"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
