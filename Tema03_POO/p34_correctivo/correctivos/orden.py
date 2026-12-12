class RecambioUsado:
    def __init__(self, precio_recambio: float):
        self.coste = precio_recambio


class OrdenReparacion:
    def __init__(self):
        self.__recambios = []

    def agregar_recambio(self, recambio_item: "RecambioUsado") -> None:
        self.__recambios.append(recambio_item)

    def calcular_total_reparacion(self) -> float:
        total = 0.0
        for RecambioUsado in self.__recambios:
            total += RecambioUsado.coste
        return total
