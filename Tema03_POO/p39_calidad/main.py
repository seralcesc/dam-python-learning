# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 39: Evaluador de Inspección Visual de Piezas
# Descripción: 1 Paquete: evaluacion_calidad
#
# Evaluar un lote de inspecciones de calidad y calcular el porcentaje de
# conformidad escalado de 0.0 a 10.0.
#
# ============================================================

import sys

from evaluacion_calidad.inspeccion import EvaluadorLote, ItemPieza


def ejecutar_aplicacion():
    print("=== CONTROL DE CALIDAD Y CONFORMIDAD ===")
    if len(sys.argv) == 3:
        aceptadas = int(sys.argv[1])
        totales = int(sys.argv[2])
    else:
        aceptadas = int(input("Piezas conformes aceptadas: "))
        totales = int(input("Piezas totales inspeccionadas: "))

    print("-------------------------------------------")

    evaluador = EvaluadorLote()

    for i in range(totales):
        es_ok = i < aceptadas
        pieza = ItemPieza(f"Pieza-{i + 1:02d}", es_ok)
        evaluador.agregar_pieza(pieza)

    nota = evaluador.evaluar_conformidad_global()

    print(f"🔍 Inspección Lote Finalizada | Nota de Calidad: {nota:.2f} / 10")


if __name__ == "__main__":
    ejecutar_aplicacion()
