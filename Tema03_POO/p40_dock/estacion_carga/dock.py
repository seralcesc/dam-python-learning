from agv_unit.robot_agv import RobotAGVUnit


class EstacionRecargaAGV:
    def __init__(self, nom_estacion: str, cap_max_slots: int = 8):
        self.nombre_estacion = nom_estacion
        self.capacidad_max = cap_max_slots
        self.__acoplados: list[RobotAGVUnit] = []

    @property
    def acoplados(self):
        return self.__acoplados

    def aclopar_agv(self, robot_unidad: RobotAGVUnit) -> bool:
        espacios_libres = self.capacidad_max - len(self.__acoplados)
        if espacios_libres > 0:
            self.__acoplados.append(robot_unidad)
            return True

        else:
            return False
