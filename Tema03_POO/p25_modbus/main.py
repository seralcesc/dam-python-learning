# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 25: Pasarela de Control Industrial (ABC)
# Descripción: 2 Paquetes: contratos_dev / protocolos
#
# Definir el método abstracto enviar_comando() con abc.ABC e implementarlo
# en la clase concreta ModbusTCP.
#
# ============================================================

import sys

from protocolos.modbus import ModbusTCP


def ejecutar_aplicacion():
    print("=== COMUNICACIONES MODBUS TCP INDUSTRIAL ===")
    if len(sys.argv) == 3:
        ip_esclavo = sys.argv[1]
        orden_cmd = sys.argv[2]
    else:
        ip_esclavo = input("Dirección IP del equipo esclavo: ")
        orden_cmd = input("Comando de control a enviar: ")

    print("-------------------------------------------")

    pasarela = ModbusTCP(ip_esclavo)
    estado = pasarela.enviar_comando(orden_cmd)

    print(
        f"📟 [MODBUS TCP {pasarela.ip_esclavo}:{pasarela.puerto}] Orden {orden_cmd} ejecutada {estado}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
