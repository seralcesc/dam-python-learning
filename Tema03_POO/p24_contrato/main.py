# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 24: Contrato Servicio Mantenimiento
# Descripción: 1 Paquete: contratos_ot
#
# Calcular el coste global de un contrato multiplicando el número de horas
# de intervención por la tarifa acordada.
#
# ============================================================

import sys

from contratos_ot.mantenimiento import ContratoAnualOT


def ejecutar_aplicacion():
    print("=== GESTIÓN DE CONTRATOS DE MANTENIMIENTO ===")
    if len(sys.argv) == 4:
        cliente = sys.argv[1]
        horas_contratadas = int(sys.argv[2])
        precio_hora = float(sys.argv[3])
    else:
        cliente = input("Nombre de la planta cliente: ")
        horas_contratadas = int(
            input("Horas anuales de soporte contratadas: ")
        )
        precio_hora = float(input("Precio por hora de técnico (€): "))

    print("-------------------------------------------")

    contrato1 = ContratoAnualOT(cliente, horas_contratadas, precio_hora)
    nombre = contrato1.cliente
    horas = contrato1.horas_contratadas
    total = contrato1.calcular_factura_anual()

    print(f"🏢 Contrato Anual {nombre} | {horas} Horas | Total: {total:.2f}€")


if __name__ == "__main__":
    ejecutar_aplicacion()
