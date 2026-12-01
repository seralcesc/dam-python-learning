from embalaje.caja import CajaEstandar


class PalePaletizador:
    def __init__(self):
        self.__cajas: list[CajaEstandar] = []

    @property
    def cajas(self) -> list[CajaEstandar]:
        return self.__cajas.copy()

    def agregar_caja(self, caja_obj: CajaEstandar) -> None:
        self.__cajas.append(caja_obj)

    def calcular_peso_total_kg(self) -> float:
        peso_total = 0.0
        for caja in self.__cajas:
            peso_total += caja.peso_kg
        return peso_total
