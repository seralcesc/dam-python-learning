# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 20: Tasa de Envíos Logística AGC
# Descripción: 1 Paquete: agv_transport
#
# Incorporar el coste de peaje de cambio de planta sobrescribiendo el método
# de tarifa en la subclase EnvioInterplanta.
#
# ============================================================

import sys

from agv_transport.orden import EnvioInterplanta


def ejecutar_aplicacion():
    print("=== LOGÍSTICA DE TRANSPORTE AUTOMATIZADO AGC ===")
    if len(sys.argv) == 3:
        coste_base = float(sys.argv[1])
        planta_destino = sys.argv[2]
    else:
        coste_base = float(input("Coste base del movimiento (€): "))
        planta_destino = input("Planta industrial de destino: ")

    print("-------------------------------------------")

    orden1 = EnvioInterplanta(coste_base, planta_destino)
    destino = orden1.planta_destino
    coste = orden1.coste_base
    coste_total = orden1.calcular_coste()

    print(
        f"🚚 Transporte AGC hacia {destino} | Coste base: {coste}€ | Total: {coste_total:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
