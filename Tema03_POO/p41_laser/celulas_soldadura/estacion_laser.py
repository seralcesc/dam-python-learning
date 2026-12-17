from Tema03_POO.p41_laser.optica_laser.generador import GeneradorLaser


class CelulaSoldadura:
    __contador_celulas: int = 0

    def __init__(self, nombre_celula: str, potencia_w: float) -> None:
        CelulaSoldadura.__contador_celulas += 1
        self.id_celula = CelulaSoldadura.__contador_celulas
        self.nombre = nombre_celula
        self.laser = GeneradorLaser(potencia_w)
