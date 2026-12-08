from sensores_f.base import SensorFlujo


class Caudalimetro(SensorFlujo):
    def __init__(self, id_sonda_in: str, caudal_medido: float):
        super().__init__(id_sonda_in)
        self.caudal_lmin = caudal_medido

    def evaluar_alerta_fuga(self) -> str:
        medida = self.caudal_lmin
        if medida < 10.0:
            return "ALERTA_FUGA"
        else:
            return "NORMAL"
