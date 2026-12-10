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


def ejecutar_aplicacion():
    print("=== TÍTULO ===")
    if len(sys.argv) == 2:
        dato = sys.argv[1]
    else:
        dato = input("Introduce dato: ")

    print("-------------------------------------------")


if __name__ == "__main__":
    ejecutar_aplicacion()
