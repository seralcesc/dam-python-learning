# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Auditoría de Baterías de Drones
# Descripción: 2 paquetes (flota_drones / auditoria)
#
# (Lista privada + @property seguro + Clase evaluadora + Bucle simulado)
# Lista privada __drones, acceso desde otro paquete mediante @property con
# .copy(), filtrado con for + if (sin poner el return dentro del bucle) y
# simulación en main.py.
#
# ============================================================

import sys

from Tema03_POO.p42_auditoria.auditoria.supervisor import SupervisorVuelo
from Tema03_POO.p42_auditoria.flota_drones.hangar import (
    DronInspeccion,
    HangarDrones,
)


def ejecutar_aplicacion():
    print("=== AUDITORÍA DE FLOTA DE DRONES ===")
    if len(sys.argv) == 3:
        total_drones = int(sys.argv[1])
        drones_bateria_baja = int(sys.argv[2])
    else:
        total_drones = int(input("Total de drones en hangar: "))
        drones_bateria_baja = int(input("Drones con batería baja (<40%): "))

    print("-------------------------------------------")

    hangar = HangarDrones()

    for i in range(total_drones):
        codigo = f"RTK-{i + 1:02d}"
        if i < drones_bateria_baja:
            bateria = 25
        else:
            bateria = 85
        dron = DronInspeccion(codigo, bateria)
        hangar.registrar_dron(dron)

    total_unidades = len(hangar.drones)
    supervisor = SupervisorVuelo()
    aptos_vuelo = supervisor.contar_aptos_vuelo(hangar)

    print(
        f"Hangar Auditado: {total_unidades} unidades | Aptos para misión: {aptos_vuelo} drones"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
