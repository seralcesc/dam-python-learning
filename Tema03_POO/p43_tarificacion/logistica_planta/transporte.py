class PorteInterno:
    def __init__(self, id_porte: str, peso_kg: float) -> None:
        self.id_porte = id_porte
        self.peso_kg = peso_kg

    def calcular_coste(self) -> float:
        return self.peso_kg * 0.50


class PorteRefrigerado(PorteInterno):
    def __init__(self, id_porte: str, peso_kg: float, temp_objetivo: float):
        super().__init__(id_porte, peso_kg)
        self.temp_objetivo = temp_objetivo

    def calcular_coste(self) -> float:
        if self.temp_objetivo < 0.0:
            plus = 35.00
        else:
            plus = 20.00
        return super().calcular_coste() + plus
