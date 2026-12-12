# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       12/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 30: Formateador de Reportes SCADA (ABC)
# Descripción: 1 Paquete: reportes_scada
#
# Diseñar una jerarquía abstracta para dar formato estándar a los nombres de
# reportes de producción SCADA.
#
# ============================================================

import sys

from reportes_scada.exportador import FormateadorLOG


def ejecutar_aplicacion():
    print("=== GENERADOR DE REGISTROS LOG SCADA ===")
    if len(sys.argv) == 2:
        codigo = sys.argv[1]
    else:
        codigo = input("Introduce el código de reporte asignado: ")

    print("-------------------------------------------")

    formateador = FormateadorLOG(codigo)
    registro = formateador.generar_nombre()

    print(f"📄 [REPORTE SCADA OK] Archivo registrado: {registro}")


if __name__ == "__main__":
    ejecutar_aplicacion()
