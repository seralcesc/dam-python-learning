from interfaces.luminaria import LuminariaInteligente


class FocoZigbee(LuminariaInteligente):
    def __init__(
        self,
        id_dispositivo: str,
        canal: int = 11,
        intensidad_defecto: int = 50,
    ):
        self.identificador = id_dispositivo
        self.canal_red = canal
        self.intensidad_actual = intensidad_defecto

    def ajustar_brillo(self, porcentaje: int) -> str:
        return f"💡 [ZIGBEE {self.identificador} | Canal {self.canal_red}] Brillo ajustado al {porcentaje}%"
