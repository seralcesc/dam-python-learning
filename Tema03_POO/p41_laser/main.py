# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Célula de Soldadura Láser
# Descripción: 2 paquetes (optica_laser / celulas_soldadura)
#
# Composición estricta + @property con validación + Atributo de clase)
# Instanciar un componente con parámetros dentro del __init__ del contenedor
# (tu Ficha 19), proteger atributos con setters (ValueError), contador global
# de clase y navegación por puntos desde main.py.
#
# ============================================================

import sys

from Tema03_POO.p41_laser.celulas_soldadura.estacion_laser import (
    CelulaSoldadura,
)


def ejecutar_aplicacion():
    print("=== CONTROL DE CÉLULA DE SOLDADURA LÁSER ===")
    if len(sys.argv) == 3:
        nombre_celula = sys.argv[1]
        potencia_generador = float(sys.argv[2])
    else:
        nombre_celula = input("Nombre de la célula: ")
        potencia_generador = float(
            input("Potencia óptica del generador (W): ")
        )

    print("-------------------------------------------")

    celula = CelulaSoldadura(nombre_celula, potencia_generador)
    contador = celula.id_celula
    nombre = celula.nombre
    potencia = celula.laser.potencia_w

    print(
        f"[CÉLULA #{contador}] {nombre} | Generador integrado: {potencia:.1f} W"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
