# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       01/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 13: Célula de Paletizado Robotizado
# Descripción: 2 Paquetes: embalaje / celula
#
# Acumular cajas del tipo CajaEstandar en una lista tipada con typing y obtener
# el peso total del palé.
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

    caja1 = CajaEstandar("001", peso_caja1)
    caja2 = CajaEstandar("002", peso_caja2)

    pale = PalePaletizador()
    pale.agregar_caja(caja1)
    pale.agregar_caja(caja2)

    num_cajas = len(pale.cajas)
    peso_total = pale.calcular_peso_total_kg()

    print(
        f"📦 Palé Célula ROB-01 | {num_cajas} Cajas apiladas | Peso Total: {peso_total:.2f} kg"
        f"📦 Palé Célula ROB-01 | {num_cajas} Cajas apiladas | Peso Total: {peso_total:.2f} kg"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
