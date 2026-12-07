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

from encriptacion.evaluador import EvaluadorHashOT
from enmascarado.mascara import OcultarHash


def ejecutar_aplicacion():
    print("=== AUDITORÍA CRIPTOGRÁFICA CAN BUS ===")
    if len(sys.argv) == 2:
        key_original = sys.argv[1]
    else:
        key_original = input("Introduce la clave Hash de comunicación OT: ")

    print("-------------------------------------------")

    evaluador = EvaluadorHashOT(key_original)
    estado = evaluador.evaluar_cumplimiento()

    enmascarador = OcultarHash()
    clave_oculta = enmascarador.enmascarar(key_original)

    print(f"🔐 Hash OT analizado | Estado: {estado} | {clave_oculta}")


if __name__ == "__main__":
    ejecutar_aplicacion()
