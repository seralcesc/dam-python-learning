# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       12/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 31: Comparador de Sensores RFID (__eq__)
# Descripción: 2 Paquetes: rfid / validacion_ot
#
# Sobrescribir el operador dunder __eq__ (==) para verificar si dos etiquetas
# RFID de palé coinciden.
#
# ============================================================

import sys

from rfid.tag import EtiquetaRFID
from validacion_ot.lectura import ValidadorRFID


def ejecutar_aplicacion():
    print("=== SISTEMA DE LECTURA RFID INDUSTRIAL ===")
    if len(sys.argv) == 3:
        tag_1 = sys.argv[1]
        tag_2 = sys.argv[2]
    else:
        tag_1 = input("Código EPC Etiqueta 1: ")
        tag_2 = input("Código EPC Etiqueta 2: ")

    print("-------------------------------------------")

    etiqueta1 = EtiquetaRFID(tag_1)
    etiqueta2 = EtiquetaRFID(tag_2)

    validador = ValidadorRFID()
    resultado = validador.comprobar_coincidencia(etiqueta1, etiqueta2)

    print(f"🏷️ ¿Etiqueta 1 es idéntica a Etiqueta 2?: {resultado}")


if __name__ == "__main__":
    ejecutar_aplicacion()
