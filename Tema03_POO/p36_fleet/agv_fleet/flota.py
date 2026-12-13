class RobotAGV:
    def __init__(self, id_agv_in: str):
        self.id_agv = id_agv_in


class GestorFlotaAGV:
    def __init__(self):
        self.__agvs = []

    def agregar_agv(self, robot_obj: RobotAGV) -> None:
        self.__agvs.append(robot_obj)

    def contar_unidades_activas(self) -> int:
        return len(self.__agvs)
