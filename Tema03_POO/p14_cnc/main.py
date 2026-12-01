# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       01/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 14: Lote de Mecanizado CNC
# Descripción: 1 Paquete: cnc
#
# Acumular cajas del tipo CajaEstandar en una lista tipada con typing y obtener
# el peso total del palé.
#
# ============================================================

import sys

from cnc.mecanizado import LoteMecanizado, OperacionCNC


def ejecutar_aplicacion():
    print("=== CENTRO DE MECANIZADO CNC 5 EJES ===")
    if len(sys.argv) == 3:
        desbaste = int(sys.argv[1])
        acabado = int(sys.argv[2])
    else:
        desbaste = int(input("Duración fase Desbaste (seg): "))
        acabado = int(input("Duración fase Acabado (seg): "))

    print("-------------------------------------------")

    op1 = OperacionCNC("Desbaste", desbaste)
    op2 = OperacionCNC("Acabado", acabado)

    lote = LoteMecanizado()
    lote.agregar_operacion(op1)
    lote.agregar_operacion(op2)
    cantidad_fases = len(lote.operaciones)
    tiempo = lote.obtener_tiempo_ciclo()

    print(
        f"⚙️ Lote CNC 'Programa_01' | {cantidad_fases} Fases | Tiempo Ciclo: {tiempo}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
