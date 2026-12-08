# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       07/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 18: Nómina de Ingenieros 4.0
# Descripción: 1 Paquete: rrhh_ot
#
# Sobrescribir el método de cálculo de nómina en la subclase IngenieroRobotica
# sumando un plus por especialización.
#
# ============================================================

import sys

from rrhh_ot.personal import IngenieroRobotica


def ejecutar_aplicacion():
    print("=== RECURSOS HUMANOS DE INGENIERÍA ===")
    if len(sys.argv) == 4:
        nombre = sys.argv[1]
        sueldo_base = float(sys.argv[2])
        lenguaje_robot = sys.argv[3]
    else:
        nombre = input("Nombre del especialista: ")
        sueldo_base = float(input("Sueldo base contractual (€): "))
        lenguaje_robot = input("Lenguaje de programación de robots: ")

    print("-------------------------------------------")

    ingeniero = IngenieroRobotica(nombre, sueldo_base, lenguaje_robot)
    nombre_empleado = ingeniero.nombre
    sueldo_final = ingeniero.calcular_sueldo()
    lenguaje = ingeniero.lenguaje_robot

    print(
        f"💼 Ing. {nombre_empleado} ({lenguaje}) | Sueldo Final: {sueldo_final:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
