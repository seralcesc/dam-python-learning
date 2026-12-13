from oee_data.metricas import FactorOEE


class EvaluadorOEE:
    def __init__(self):
        pass

    def calcular_oee_porcentaje(self, factor_obj: FactorOEE) -> float:
        total = (
            factor_obj.calidad
            * factor_obj.disponibilidad
            * factor_obj.rendimiento
        ) * 100
        return total
