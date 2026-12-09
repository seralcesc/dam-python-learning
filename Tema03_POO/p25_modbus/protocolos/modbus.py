from contratos_dev.interfaz_dev import DispositivoIndustrial


class ModbusTCP(DispositivoIndustrial):
    def __init__(self, ip_target: str, puerto_num: int = 502):
        self.ip_esclavo = ip_target
        self.puerto = puerto_num

    def enviar_comando(self, orden_cmd: str) -> str:
        return "OK"
