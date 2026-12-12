# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       12/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 34: Registro de Mantenimiento Correctivo
# Descripción: 1 Paquete: correctivos
#
# Acumular costes de recambios en una orden de reparación para calcular el
# importe total del fallo técnico.
#
# ============================================================

import sys

from correctivos.orden import OrdenReparacion, RecambioUsado


def ejecutar_aplicacion():
    print("=== ORDEN DE MANTENIMIENTO CORRECTIVO ===")
    if len(sys.argv) == 3:
        coste_1 = float(sys.argv[1])
        coste_2 = float(sys.argv[2])
    else:
        coste_1 = float(input("Coste de Recambio 1 (€): "))
        coste_2 = float(input("Coste de Recambio 2 (€): "))

    print("-------------------------------------------")

    orden1 = OrdenReparacion()

    pieza_a = RecambioUsado(coste_1)
    pieza_b = RecambioUsado(coste_2)
    orden1.agregar_recambio(pieza_a)
    orden1.agregar_recambio(pieza_b)

    total = orden1.calcular_total_reparacion()

    print(
        f"🔧 Orden de Reparación OT | 2 Recambios | Coste Total: {total:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
