# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 23: Monitor de Caudalímetro Industrial
# Descripción: 2 Paquetes: sensores_f / fluidos
#
# Modelar sensores en sensores_f y emitir alertas de fuga en fluidos si el
# flujo desciende de 10.0 L/min.
#
# ============================================================

import sys

from fluidos.caudal import Caudalimetro


def ejecutar_aplicacion():
    print("=== TELEMETRÍA DE RED DE FLUIDOS ===")
    if len(sys.argv) == 3:
        id_sonda = sys.argv[1]
        caudal_lmin = float(sys.argv[2])
    else:
        id_sonda = input("Identificador del caudalímetro: ")
        caudal_lmin = float(input("Caudal medido en tubería (L/min): "))

    print("-------------------------------------------")

    caudalimetro1 = Caudalimetro(id_sonda, caudal_lmin)

    nombre = caudalimetro1.id_sonda
    medicion = caudalimetro1.caudal_lmin
    mensaje = caudalimetro1.evaluar_alerta_fuga()

    print(
        f"💧 [ALERTA FLUIDOS] Caudalímetro {nombre} registra {medicion} L/min -> {mensaje}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
