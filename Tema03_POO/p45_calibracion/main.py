# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Lote de Calibración y Comparador
# Descripción: 1 paquete (metrologia)
#
# (Métodos dunder __eq__, __gt__, __len__ + Lista privada)
# Definir métodos especiales con doble guion bajo (__eq__, __gt__, __len__) e
# invocarlos desde fuera usando exclusivamente operadores (==, >) y funciones
# integradas (len()).
#
# ============================================================

import sys

from Tema03_POO.p45_calibracion.metrologia.patron import (
    GalgaCalibracion,
    MaletinGalgas,
)


def ejecutar_aplicacion():
    print("=== CONTROL METROLÓGICO DE GALGAS ===")
    if len(sys.argv) == 3:
        espesor_a = float(sys.argv[1])
        espesor_b = float(sys.argv[2])
    else:
        espesor_a = float(input("Espesor Galga A (mm): "))
        espesor_b = float(input("Espesor Galga B (mm): "))

    print("-------------------------------------------")

    galga_a = GalgaCalibracion("Galga A", espesor_a)
    galga_b = GalgaCalibracion("Galga B", espesor_b)

    maletin = MaletinGalgas()
    maletin.guardar_galga(galga_a)
    maletin.guardar_galga(galga_b)

    cantidad = len(maletin)
    comparacion = galga_a == galga_b
    mayor = galga_a > galga_b

    print(
        f"Galgas en maletín: {cantidad} | ¿Son iguales?: {comparacion} | ¿Es Galga A > Galga B?: {mayor}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
