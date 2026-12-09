# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       09/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 26: Alarmas Multicanal de Planta (ABC)
# Descripción: 1 Paquete: sistema_alarmas
#
# Iterar polimórficamente sobre una lista de emisores de alertas de planta e
# invocar el método abstracto disparar().
#
# ============================================================

import sys

from sistema_alarmas.emisores import NotificacionSCADA, SirenaFisica


def ejecutar_aplicacion():
    print("=== SISTEMA INTEGRADO DE ALARMAS DE PLANTA ===")
    if len(sys.argv) == 2:
        id_zona = sys.argv[1]
    else:
        id_zona = input("Identificador de la Zona Industrial: ")

    print("-------------------------------------------")

    aviso = SirenaFisica(id_zona)
    notificacion = NotificacionSCADA(id_zona)
    aviso_1 = aviso.disparar()
    notificacion_1 = notificacion.disparar()

    print(f"{aviso_1} | {notificacion_1}")


if __name__ == "__main__":
    ejecutar_aplicacion()
