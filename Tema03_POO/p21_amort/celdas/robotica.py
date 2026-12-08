from finanzas_ot.activo import ActivoIndustrial


class CeldaRobotizada(ActivoIndustrial):
    def __init__(
        self, nom_activo: str, valor_inicial_val: float, pct_amort: float
    ):
        super().__init__(nom_activo, valor_inicial_val)
        self.factor_amortizacion = pct_amort

    def aplicar_amortizacion(self) -> float:
        amortizacion = (self.valor_residual * self.factor_amortizacion) / 100
        self.valor_residual -= amortizacion
        return self.valor_residual
