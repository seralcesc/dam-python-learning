# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 40: Control de Capacidad Estación de Recarga AGV
# Descripción: 2 Paquetes: agv_unit / estacion_carga
#
# Gestionar los puestos de recarga de baterías en estaciones robóticas
# controlando que no se supere el límite físico.
#
# ============================================================

import sys

from agv_unit.robot_agv import RobotAGVUnit
from estacion_carga.dock import EstacionRecargaAGV


def ejecutar_aplicacion():
    print("=== ESTACIÓN DE RECARGA AUTOMÁTICA AGV ===")
    if len(sys.argv) == 3:
        nombre_estacion = sys.argv[1]
        acoplados = int(sys.argv[2])
    else:
        nombre_estacion = input("Nombre de la estación de carga: ")
        acoplados = int(input("AGVs acoplados en proceso de recarga: "))

    print("-------------------------------------------")

    estacion = EstacionRecargaAGV(nombre_estacion)
    nombre = estacion.nombre_estacion
    total = estacion.capacidad_max

    for i in range(acoplados):
        bateria = 50
        robot = RobotAGVUnit(f"Robot-{i + 1:02d}", bateria)
        estacion.aclopar_agv(robot)

    ocupados = len(estacion.acoplados)

    print(
        f"⚡ Estación {nombre} | Slots de recarga ocupados: {ocupados}/{total}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
