# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       12/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 35: Estación de Control Calidad Visión 2D
# Descripción: 2 Paquetes: optica / inspec_vision
#
# Componer la inspección agregando las especificaciones de la cámara de
# visión artificial dentro de la estación.
#
# ============================================================

import sys

from inspec_vision.estacion import EstacionCalidad


def ejecutar_aplicacion():
    print("=== CÉLULA DE VISIÓN ARTIFICIAL QUALITY ===")
    if len(sys.argv) == 3:
        nombre = sys.argv[1]
        sensor = float(sys.argv[2])
    else:
        nombre = input("Identificador de la estación de inspección: ")
        sensor = float(input("Resolución del sensor óptico (MP): "))

    print("-------------------------------------------")

    estacion = EstacionCalidad(nombre, sensor)
    identificador = estacion.id_estacion
    camara = estacion.camara.resolucion_mp

    print(
        f"👁️ Estación {identificador} | Cámara: {camara} | Sistema Operativo OK"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
