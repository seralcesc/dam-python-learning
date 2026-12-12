from optica.camara import CamaraIndustrial


class EstacionCalidad:
    def __init__(self, nom_estacion: str, mp_sensor: float):
        self.id_estacion = nom_estacion
        self.camara = CamaraIndustrial(mp_sensor)

    def evaluar_piezas_minuto(self, num_piezas: int) -> float:
        return num_piezas * 1.0
