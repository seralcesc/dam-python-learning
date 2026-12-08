# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 21: Presupuesto de Célula de Manufactura
# Descripción: 2 Paquetes: finanzas_ot / celdas
#
# Modelar inversiones en finanzas_ot e incorporar amortizaciones sobre el
# saldo protegido en celdas.
#
# ============================================================

import sys

from celdas.robotica import CeldaRobotizada


def ejecutar_aplicacion():
    print("=== VALORACIÓN DE ACTIVOS INDUSTRIALES ===")
    if len(sys.argv) == 4:
        denominacion = sys.argv[1]
        valor_residual = float(sys.argv[2])
        amortizacion = float(sys.argv[3])
    else:
        denominacion = input("Denominación del activo industrial: ")
        valor_residual = float(input("Valor inicial contractual (€): "))
        amortizacion = float(input("Porcentaje de amortización anual (%): "))

    print("-------------------------------------------")

    celda1 = CeldaRobotizada(denominacion, valor_residual, amortizacion)
    nombre = celda1.denominacion
    amort_restante = celda1.aplicar_amortizacion()

    print(f"🏢 {nombre} | Valor tras amortización: {amort_restante:.2f}€")


if __name__ == "__main__":
    ejecutar_aplicacion()
