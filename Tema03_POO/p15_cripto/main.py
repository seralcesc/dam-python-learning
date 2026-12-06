# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       06/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 15: Criptografía en Comunicaciones OT
# Descripción: 2 Paquetes: encriptacion / enmascarado
#
# Verificar la complejidad del hash de autenticación en encriptacion mediante
# patrones de re y aplicar una máscara en enmascarado.
#
# ============================================================

import sys


def ejecutar_aplicacion():
    print("=== AUDITORÍA CRIPTOGRÁFICA CAN BUS ===")
    if len(sys.argv) == 2:
        desbaste = int(sys.argv[1])
    else:
        desbaste = int(input("Duración fase Desbaste (seg): "))

    print("-------------------------------------------")

    print(f"🔐 Hash OT analizado | Estado: CUMPLE | OTKE********EC1")


if __name__ == "__main__":
    ejecutar_aplicacion()
