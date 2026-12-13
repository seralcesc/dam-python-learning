class SondaPT100:
    def __init__(self, id_sonda_in: str):
        self.id_sonda = id_sonda_in
        self.__muestras: list[float] = []

    @property
    def muestras(self):
        return self.__muestras

    def agregar_muestra(self, temp_media: float) -> None:
        self.__muestras.append(temp_media)
