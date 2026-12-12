# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       12/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 33: Gemelo Digital de Robot Antropomórfico
# Descripción: 2 Paquetes: motores_ot / robot_twin
#
# Modelar composición instanciando el objeto ServomotorIndustrial en el
# constructor del robot.
#
# ============================================================

import sys

from robot_twin.ensamblaje import RobotIndustrialTwin


def ejecutar_aplicacion():
    print("=== GEMELO DIGITAL DE ROBOT INDUSTRIAL ===")
    if len(sys.argv) == 4:
        nombre = sys.argv[1]
        modelo = sys.argv[2]
        par = float(sys.argv[3])
    else:
        nombre = input("Nombre del Robot Industrial: ")
        modelo = input("Modelo del Servomotor de Base: ")
        par = float(input("Par del Servomotor (Nm): "))

    print("-------------------------------------------")

    robot1 = RobotIndustrialTwin(nombre, modelo, par)
    nombre_robot = robot1.nombre
    modelo_robot = robot1.servo_principal.modelo
    par_robot = robot1.servo_principal.torque_nm

    print(
        f"🤖 Robot: {nombre_robot} | Servomotor integrado: {modelo_robot} a {par_robot} Nm"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
