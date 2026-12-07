# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       07/12/2026
# Archivo:     main.py
# Ejercicio:   Proyecto 17: Flota de Vehículos Industriales (Herencia)
# Descripción: 2 Paquetes: base_maquinaria / logística
#
# Heredar los atributos de la superclase Maquinaria en la clase derivada
# CarretillaElevadora usando super().__init__().
#
# ============================================================

import sys

from logistica.carretilla import CarretillaElevadora


def ejecutar_aplicacion():
    print("=== PARQUE DE MAQUINARIA INDUSTRIAL ===")
    if len(sys.argv) == 4:
        marca = sys.argv[1]
        modelo = sys.argv[2]
        carga_maxima_tn = float(sys.argv[3])

    else:
        marca = input("Marca de la carretilla elevadora: ")
        modelo = input("Modelo: ")
        carga_maxima_tn = float(input("Capacidad máxima de elevación (Tn): "))

    print("-------------------------------------------")

    carretilla1 = CarretillaElevadora(marca, modelo, carga_maxima_tn)

    print(f"🚜 {carretilla1.resumen_tecnico()}")


if __name__ == "__main__":
    ejecutar_aplicacion()
