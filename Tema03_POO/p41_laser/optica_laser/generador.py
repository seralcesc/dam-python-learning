class GeneradorLaser:
    def __init__(self, potencia_w: float) -> None:
        self.potencia_w = potencia_w

    @property
    def potencia_w(self):
        return self.__potencia_w

    @potencia_w.setter
    def potencia_w(self, nuevo_valor):
        if nuevo_valor <= 0.0 or nuevo_valor > 5000.0:
            raise ValueError("Potencia láser fuera de rango operativo")
        self.__potencia_w = nuevo_valor
