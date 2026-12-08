class ContratoBase:
    pass


class ContratoAnualOT(ContratoBase):
    def __init__(
        self, nom_cliente: str, total_horas: int, tarifa_por_hora: float
    ):
        self.cliente = nom_cliente
        self.horas_contratadas = total_horas
        self.precio_hora = tarifa_por_hora

    def calcular_factura_anual(self) -> float:
        return self.horas_contratadas * self.precio_hora
