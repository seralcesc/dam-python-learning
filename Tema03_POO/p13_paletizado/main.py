# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       01/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 13: Célula de Paletizado Robotizado
# Descripción: 2 Paquetes: embalaje / celula
#
# Acumular cajas del tipo CajaEstandar en una lista tipada con typing y obtener el peso total del palé.
#
# ============================================================

import sys

from celula.pale import PalePaletizador
from embalaje.caja import CajaEstandar


def ejecutar_aplicacion():
    print("=== CÉLULA ROBOTIZADA DE PALETIZADO ===")
    if len(sys.argv) == 3:
        peso_caja1 = float(sys.argv[1])
        peso_caja2 = float(sys.argv[2])
    else:
        peso_caja1 = float(input("Peso de la Caja 1 (kg): "))
        peso_caja2 = float(input("Peso de la Caja 2 (kg): "))

    print("-------------------------------------------")

    caja1 = CajaEstandar("001")
    print(
        f"📦 Palé Célula ROB-01 | {num_cajas} Cajas apiladas | Peso Total: {peso_total} kg"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
