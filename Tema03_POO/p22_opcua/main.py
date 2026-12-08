# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 22: Comprobación de Tipo de Driver OPC-UA
# Descripción: 1 Paquete: coms_opc
#
# Validar mediante isinstance() si un conector de campo pertenece a la clase
# base DriverOPCUA.
#
# ============================================================

import sys

from coms_opc.drivers import DriverOPCUA, DriverSiemensS7


def ejecutar_aplicacion():
    print("=== INTERFAZ DE COMUNICACIONES INDUSTRIALES ===")
    if len(sys.argv) == 4:
        endpoint = sys.argv[1]
        rack = int(sys.argv[2])
        slot = int(sys.argv[3])
    else:
        endpoint = input("Endpoint OPC-UA configurado: ")
        rack = int(input("Rack de PLC: "))
        slot = int(input("Slot: "))

    print("-------------------------------------------")

    driver = DriverSiemensS7(endpoint, rack, slot)
    es_driver = isinstance(driver, DriverOPCUA)

    print(f"🔌 Driver S7 {driver.endpoint} | ¿Es DriverOPCUA?: {es_driver}")


if __name__ == "__main__":
    ejecutar_aplicacion()
