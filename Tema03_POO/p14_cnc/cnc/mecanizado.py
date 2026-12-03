class OperacionCNC:
    def __init__(self, nom_fase: str, tiempo_seg: int):
        self.nombre = nom_fase
        self.duracion_seg = tiempo_seg


class LoteMecanizado:
    def __init__(self):
        self.__operaciones: list[OperacionCNC] = []

    @property
    def operaciones(self) -> list[OperacionCNC]:
        return self.__operaciones

    def agregar_operacion(self, operacion_obj: OperacionCNC) -> None:
        self.__operaciones.append(operacion_obj)

    def obtener_tiempo_ciclo(self) -> str:
        segundos = 0
        for operacion in self.__operaciones:
            segundos += operacion.duracion_seg
        minutos = segundos // 60
        segundos = segundos % 60
        return f"{minutos} min {segundos} seg"
