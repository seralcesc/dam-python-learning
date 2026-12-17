from Tema03_POO.p44_bus.contratos_iiot.dispositivo import ActuadorBase


class ValvulaProporcional(ActuadorBase):
    def __init__(self, tag: str, apertura_pct: int):
        super().__init__(tag)
        self.apertura_pct = apertura_pct

    def ejecutar_maniobra(self) -> str:
        return f"{self} Válvula posicionada al {self.apertura_pct}%"


class VariadorBomba(ActuadorBase):
    def __init__(self, tag: str, frecuencia_hz: float):
        super().__init__(tag)
        self.frecuencia_hz = frecuencia_hz

    def ejecutar_maniobra(self) -> str:
        return f"{self} Bomba girando a {self.frecuencia_hz} Hz"
