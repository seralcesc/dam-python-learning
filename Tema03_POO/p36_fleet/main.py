# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 36: Flota de Vehículos Robóticos AGV
# Descripción: 1 Paquete: agv_fleet
#
# Gestionar la adición de vehículos tipo RobotAGV dentro del gestor
# centralizado GestorFlotaAGV.
#
# ============================================================

import sys

from agv_fleet.flota import GestorFlotaAGV, RobotAGV


def ejecutar_aplicacion():
    print("=== CONTROL CENTRALIZADO DE FLOTA AGV ===")
    if len(sys.argv) == 3:
        nombre_1 = sys.argv[1]
        nombre_2 = sys.argv[2]
    else:
        nombre_1 = input("Identificador del AGV 1: ")
        nombre_2 = input("Identificador del AGV 2: ")

    print("-------------------------------------------")

    robot1 = RobotAGV(nombre_1)
    robot2 = RobotAGV(nombre_2)

    gestor = GestorFlotaAGV()
    gestor.agregar_agv(robot1)
    gestor.agregar_agv(robot2)
    cantidad = gestor.contar_unidades_activas()

    print(
        f"🚖 GestorFlotaAGV | Unidades operativas activas en planta: {cantidad} unidades"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
