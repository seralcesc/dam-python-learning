from componentes_ot.pieza import RecambioIndustrial


class AlmacenRecambios:
    def __init__(self):
        self.__piezas: list[RecambioIndustrial] = []

    def agregar_recambio(self, recambio_obj: RecambioIndustrial) -> None:
        self.__piezas.append(recambio_obj)

    def __len__(self) -> int:
        return len(self.__piezas)
