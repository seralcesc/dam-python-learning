# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       12/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 32: Dunder de Célula Robótica (__str__ / __repr__)
# Descripción: 1 Paquete: celula_info
#
# Implementar __str__ para operarios de planta y __repr__ para depuración del
# firmware de control.
#
# ============================================================

import sys

from celula_info.estado import CeldaRobotizadaInfo


def ejecutar_aplicacion():
    print("=== REPRESENTACIÓN DUNDER CÉLULA ROBÓTICA ===")
    if len(sys.argv) == 3:
        nombre = sys.argv[1]
        ip_controlador = sys.argv[2]
    else:
        nombre = input("Nombre de la celda robótica: ")
        ip_controlador = input("Dirección IP del controlador: ")

    print("-------------------------------------------")

    celda1 = CeldaRobotizadaInfo(nombre, ip_controlador)

    print(f"🤖 __str__: {celda1} | __repr__: {repr(celda1)}")


if __name__ == "__main__":
    ejecutar_aplicacion()
