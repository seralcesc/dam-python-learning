# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Bus de Telemetría Polimórfico
# Descripción: 2 paquetes: contratos_iiot / actuadores
#
# (ABC + @abstractmethod + Polimorfismo + __str__)
# Definir contratos obligatorios con abc.ABC, implementar métodos abstractos
# en dos clases hijas distintas, personalizar __str__ y recorrer una lista
# heterogénea sin preguntar por el tipo.
#
# ============================================================

import sys

from Tema03_POO.p44_bus.actuadores.campo import (
    ValvulaProporcional,
    VariadorBomba,
)
from Tema03_POO.p44_bus.contratos_iiot.dispositivo import ActuadorBase


def ejecutar_aplicacion():
    print("=== BUS DE ACTUADORES IIOT ===")
    if len(sys.argv) == 5:
        tag_valvula = sys.argv[1]
        apertura = int(sys.argv[2])
        tag_bomba = sys.argv[3]
        frecuencia = float(sys.argv[4])
    else:
        tag_valvula = input("Tag Válvula: ")
        apertura = int(input("Apertura (%): "))
        tag_bomba = input("Tag Bomba: ")
        frecuencia = float(input("Frecuencia (Hz): "))

    print("-------------------------------------------")

    valvula = ValvulaProporcional(tag_valvula, apertura)
    bomba = VariadorBomba(tag_bomba, frecuencia)

    # opcion manual que está bien, pero es más correcto lo de abajo.
    #    print(valvula.ejecutar_maniobra())
    #    print(bomba.ejecutar_maniobra())

    # cuando te piden polimorfismo sobre una colección heterogénea (proyecto 26),
    # se evalúa que los metas en una misma lista tipada con la clase padre
    # (ActuadorBase) y los recorras con un bucle for sin importar de qué
    # subclase sea cada elemento:

    dispositivos: list[ActuadorBase] = [valvula, bomba]
    for dispositivo in dispositivos:
        print(dispositivo.ejecutar_maniobra())


if __name__ == "__main__":
    ejecutar_aplicacion()
