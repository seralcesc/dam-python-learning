# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       08/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 19: Catálogo de Modelos CAD 3D
# Descripción: 2 Paquetes: plm / piezas
#
# Definir archivos base en plm y extender el detalle en la clase derivada
# EnsamblajeCAD dentro del paquete piezas.
#
# ============================================================

import sys

from piezas.ensamblaje import EnsamblajeCAD


def ejecutar_aplicacion():
    print("=== GESTIÓN DE CICLO DE VIDA DE PRODUCTO (PLM) ===")
    if len(sys.argv) == 4:
        nombre_archivo = sys.argv[1]
        formato = sys.argv[2]
        numero_componentes = int(sys.argv[3])
    else:
        nombre_archivo = input("Nombre del archivo de diseño CAD: ")
        formato = input("Formato del modelo 3D: ")
        numero_componentes = int(
            input("Número de piezas componentes integradas: ")
        )

    print("-------------------------------------------")

    ensamblaje = EnsamblajeCAD(nombre_archivo, formato, numero_componentes)
    ficha = ensamblaje.obtener_ficha_plm()
    print(ficha)


if __name__ == "__main__":
    ejecutar_aplicacion()
