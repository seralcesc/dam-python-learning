# ============================================================
# Autor:       Sergio Alcántara
# Fecha:       13/12/2026
# Archivo:     main.py
# Ejercicio:   Tarifación de Transporte Logístico
# Descripción: 1 paquete (logistica_planta)
#
# (Herencia + super() + Sobrescritura + isinstance())
# Reutilizar constructor y cálculo de la superclase mediante super(),
# sobrescribir métodos en una subclase y verificar jerarquía de tipos con
# isinstance().
#
# ============================================================

import sys

from Tema03_POO.p43_tarificacion.logistica_planta.transporte import (
    PorteInterno,
    PorteRefrigerado,
)


def ejecutar_aplicacion():
    print("=== FACTURACIÓN LOGÍSTICA DE PLANTA ===")
    if len(sys.argv) == 4:
        id_porte = sys.argv[1]
        peso_carga = float(sys.argv[2])
        temperatura = float(sys.argv[3])
    else:
        id_porte = input("Código del porte: ")
        peso_carga = float(input("Peso de la carga (kg):"))
        temperatura = float(input("Temperatura consigna (°C): "))

    print("-------------------------------------------")

    porte = PorteRefrigerado(id_porte, peso_carga, temperatura)

    codigo = porte.id_porte

    if not isinstance(porte, PorteInterno):
        tipo = False
    else:
        tipo = True

    coste = porte.calcular_coste()

    print(
        f"Porte {codigo} | ¿Es PorteInterno?: {tipo} | Coste Total: {coste:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
