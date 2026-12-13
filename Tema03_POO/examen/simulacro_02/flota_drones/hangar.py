class DronInspeccion:
    def __init__(self, codigo: str, bateria_pct: float) -> None:
        self.codigo = codigo
        self.bateria_pct = bateria_pct


class HangarDrones:
    def __init__(self) -> None:
        self.__drones: list[DronInspeccion] = []

    def registrar_dron(self, dron: DronInspeccion) -> None:
        self.__drones.append(dron)

    @property
    def drones(self):
        return self.__drones.copy()
