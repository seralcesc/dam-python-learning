# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       10/12/2026
# Archivo:     main.py
# Ejercicio:   1 paquete
# Descripción: Desarrollar una aplicación modular en Python
# orientada a objetos que simule el control de temperatura de una
# celda robotizada de Industria 4.0. El diseño aplicará
# encapsulación (atributos privados con métodos getter y setter
# mediante @property) y composición (una celda robotizada que
# integra un sensor en su interior), ejecutándose sin argumentos
# por consola (sys.argv)
#
# ============================================================
import random

from planta.celda_robot import CeldaRobotizada


def supervisar_planta():
    print("=== MONITORIZACIÓN INDUSTRIA 4.0 — CELDA ROBOTIZADA ===")
    nombre = input("Nombre de la celda: ")
    codigo = input("Código del sensor integrado: ")

    celda = CeldaRobotizada(nombre, codigo)
    print(f"Estado inicial: {celda.mostrar_estado()}")

    input("Pulse ENTER para simular lectura térmica en producción...")

    nueva_temp = random.randint(20, 95)
    print(f"Lectura térmica generada: {nueva_temp}°C")
    print("------------------------------------------------------")

    celda.sensor.temperatura = nueva_temp
    print(celda.mostrar_estado())


if __name__ == "__main__":
    supervisar_planta()
