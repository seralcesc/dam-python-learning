# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       06/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 16: Monitor de Carga Servidor SCADA
# Descripción: 1 Paquete: scada_sys
#
# Registrar cargas de trabajo numéricas en objetos de la clase ProcesoSCADA y
# obtener el porcentaje consumido del servidor.
#
# ============================================================

import sys

from scada_sys.monitor import MonitorSCADA, ProcesoSCADA


def ejecutar_aplicacion():
    print("=== MONITOR DE SERVIDOR SCADA CRÍTICO ===")
    if len(sys.argv) == 3:
        cpu_pct = float(sys.argv[1])
        cpu_pct2 = float(sys.argv[2])
    else:
        cpu_pct = float(input("Carga CPU Servicio Driver OPC-UA (%): "))
        cpu_pct2 = float(input("Carga CPU Servicio Historian (%): "))

    print("-------------------------------------------")

    proceso1 = ProcesoSCADA(1, cpu_pct)
    proceso2 = ProcesoSCADA(2, cpu_pct2)
    monitoreo = MonitorSCADA()
    monitoreo.agregar_proceso(proceso1)
    monitoreo.agregar_proceso(proceso2)
    carga_global = monitoreo.obtener_carga_global()

    print(f"💻 Monitor SCADA | Carga procesador global:{carga_global:.1f}%")


if __name__ == "__main__":
    ejecutar_aplicacion()
