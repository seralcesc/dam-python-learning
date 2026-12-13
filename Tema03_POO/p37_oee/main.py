# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 37: Cálculo de Eficiencia Global OEE (Composición)
# Descripción: 2 Paquetes: oee_data / evaluador_oee
#
# Componer métricas agregando factores de disponibilidad, rendimiento y
# calidad para calcular el índice OEE.
#
# ============================================================

import sys

from evaluador_oee.calculo import EvaluadorOEE
from oee_data.metricas import FactorOEE


def ejecutar_aplicacion():
    print("=== CALCULADORA OEE (EFICIENCIA GENERAL DE LOS EQUIPOS) ===")
    if len(sys.argv) == 4:
        disponibilidad = float(sys.argv[1])
        rendimiento = float(sys.argv[2])
        calidad = float(sys.argv[3])
    else:
        disponibilidad = float(input("Factor Disponibilidad (0.0 a 1.0): "))
        rendimiento = float(input("Factor Rendimiento (0.0 a 1.0): "))
        calidad = float(input("Factor Calidad (0.0 a 1.0):"))

    print("-------------------------------------------")

    metrica = FactorOEE(disponibilidad, rendimiento, calidad)
    evaluador = EvaluadorOEE()

    porcentaje = evaluador.calcular_oee_porcentaje(metrica)

    print(
        f"📊 [MÉTRICA OT] Eficiencia Global de Planta OEE: {porcentaje:.2f}%"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
