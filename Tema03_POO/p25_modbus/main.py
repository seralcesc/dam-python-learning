# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 25: Pasarela de Control Industrial (ABC)
# Descripción: 2 Paquetes: contratos_dev / protocolos
#
# Definir el método abstracto enviar_comando() con abc.ABC e implementarlo
# en la clase concreta ModbusTCP.
#
# ============================================================

import sys


def ejecutar_aplicacion():
    print("=== TÍTULO ===")
    if len(sys.argv) == 2:
        dato = sys.argv[1]
    else:
        dato = input("Introduce dato: ")

    print("-------------------------------------------")


if __name__ == "__main__":
    ejecutar_aplicacion()
