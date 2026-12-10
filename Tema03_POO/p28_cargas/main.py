# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       03/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 28: Sumador de Cargas Eléctricas (__add__)
# Descripción: 1 Paquete: electrotecnia
#
# Permitir la suma directa de consumo de amperaje entre dos circuitos
# utilizando __add__ (+).
#
# ============================================================

import sys

from electrotecnia.circuito import CargaElectrica


def ejecutar_aplicacion():
    print("=== CÁLCULO DE LÍNEAS DE DISTRIBUCIÓN ===")
    if len(sys.argv) == 3:
        amperios_a = float(sys.argv[1])
        amperios_b = float(sys.argv[2])
    else:
        amperios_a = float(input("Intensidad Línea 1 (Amperios): "))
        amperios_b = float(input("Intensidad Línea 2 (Amperios): "))

    print("-------------------------------------------")

    carga1 = CargaElectrica(amperios_a)
    carga2 = CargaElectrica(amperios_b)

    potencia_a = carga1.amperios
    potencia_b = carga2.amperios

    carga_total = carga1 + carga2

    print(
        f"⚡ Carga 1 ({potencia_a}A) + Carga 2 ({potencia_b:.2f}A) = Total: {carga_total.amperios:.2f} Amperios"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
