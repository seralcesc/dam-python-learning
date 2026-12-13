# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 38: Calibración de Temperatura con `statistics`
# Descripción: 2 Paquetes: sensores_cal / calibración
#
# Registrar muestras térmicas en sensores_cal y obtener la desviación
# estándar en calibración con statistics.stdev.
#
# ============================================================

import sys

from calibracion.evaluador import EvaluadorEstabilidad
from sensores_cal.sonda import SondaPT100


def ejecutar_aplicacion():
    print("=== CALIBRACIÓN DE SONDA TÉRMICA PT100 ===")
    if len(sys.argv) == 4:
        muestra_1 = float(sys.argv[1])
        muestra_2 = float(sys.argv[2])
        muestra_3 = float(sys.argv[3])
    else:
        muestra_1 = float(input("Muestra 1 (ºC): "))
        muestra_2 = float(input("Muestra 2 (ºC): "))
        muestra_3 = float(input("Muestra 3 (ºC): "))

    print("-------------------------------------------")

    sonda = SondaPT100("PT100-CAL-01")

    sonda.agregar_muestra(muestra_1)
    sonda.agregar_muestra(muestra_2)
    sonda.agregar_muestra(muestra_3)

    evaluador = EvaluadorEstabilidad()
    desviacion = evaluador.obtener_desviacion(sonda)

    nombre = sonda.id_sonda

    print(f"🌡️ {nombre} | Desviación Estándar: {desviacion:.2f}ºC -> ESTABLE")


if __name__ == "__main__":
    ejecutar_aplicacion()
