# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       14/12/2026
# Archivo:     main.py
# Ejercicio:   Controlador de Iluminación Inteligente (ABC
# Descripción: 2 paquetes
#
# Desarrollar una aplicación modular en Python orientada a objetos que
# simule el control de luminarias inteligentes mediante programación por
# contrato (clases abstractas). El programa debe ejecutarse directamente
# sin argumentos por línea de comandos (sys.argv), solicitando al usuario
# el identificador del foco mediante input() y generando de forma
# automática un porcentaje de brillo aleatorio entre 0 y 100 mediante el
# módulo estándar random
#
# ============================================================

import random
import sys

from dispositivos.foco_zigbee import FocoZigbee


def iniciar_control():
    print("=== SISTEMA DE ILUMINACIÓN DOMÓTICA ZIGBEE ===")
    if len(sys.argv) == 2:
        identificador = sys.argv[1]
    else:
        identificador = input("Identificador del foco inteligente: ")
        print("Intensidad inicial por defecto: 50%")

    foco = FocoZigbee(identificador)

    input("Pulse ENTER para cambiar intensidad...")

    intensidad = random.randint(1, 100)

    print(f"Intensidad aleatoria generada {intensidad}%")

    foco.intensidad_actual = intensidad

    print("-------------------------------------------")

    print(
        f"[ZIGBEE {foco.identificador} | Canal {foco.canal_red}] Brillo ajustado al {foco.intensidad_actual}%"
    )


if __name__ == "__main__":
    iniciar_control()
