class SensorTemperatura:
    def __init__(self, codigo: str, temperatura: int = 25):
        self.__codigo = codigo
        self.__temperatura = temperatura

    @property
    def temperatura(self) -> int:
        return self.__temperatura

    @temperatura.setter
    def temperatura(self, nueva_temperatura: int):
        if nueva_temperatura < 0 or nueva_temperatura > 120:
            raise ValueError(
                "Temperatura fuera de rango permitido (0 a 120°C)."
            )
        self.__temperatura = nueva_temperatura

    def resumen(self) -> str:
        return f"Sensor {self.__codigo}: {self.__temperatura}°C"


class CeldaRobotizada:
    def __init__(self, nombre: str, codigo_sensor: str):
        self.nombre = nombre
        self.sensor = SensorTemperatura(codigo_sensor)

    def mostrar_estado(self) -> str:
        return f"🏭 [CELDA {self.nombre}] Operativa | {self.sensor.resumen()}"
