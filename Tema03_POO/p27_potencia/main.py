# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       09/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 27: Comparador de Potencia de Motores (__gt__)
# Descripción: 2 Paquetes: electromecanica / evaluadores
#
# Sobrescribir el método dunder __gt__ (>) en electromecanica para comparar
# los kilovatios (kW) de dos motores.
#
# ============================================================

import sys

from electromecanica.motor import MotorTrifasico
from evaluadores.comparador import ComparadorElectrico


def ejecutar_aplicacion():
    print("=== COMPARADOR DE MÁQUINAS ELÉCTRICAS ===")
    if len(sys.argv) == 3:
        potencia_kw_a = float(sys.argv[1])
        potencia_kw_b = float(sys.argv[2])
    else:
        potencia_kw_a = float(input("Potencia Motor A (kW): "))
        potencia_kw_b = float(input("Potencia Motor B (kW): "))

    print("-------------------------------------------")

    motor1 = MotorTrifasico("Motor A", potencia_kw_a)
    motor2 = MotorTrifasico("Motor B", potencia_kw_b)

    nombre1 = motor1.id_motor
    nombre2 = motor2.id_motor
    potencia1 = motor1.potencia_kw
    potencia2 = motor2.potencia_kw
    comparador = ComparadorElectrico()
    comparacion = comparador.es_mayor_potencia(motor1, motor2)

    print(
        f"⚙️ ¿Es {nombre1} ({potencia1}kW) mayor que {nombre2} ({potencia2}kW)?: {comparacion}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
