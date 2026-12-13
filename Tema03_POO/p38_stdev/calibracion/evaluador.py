import statistics

from sensores_cal.sonda import SondaPT100


class EvaluadorEstabilidad:
    def obtener_desviacion(self, sonda_obj: SondaPT100) -> float:
        return statistics.stdev(sonda_obj.muestras)
