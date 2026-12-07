class ProcesoSCADA:
    def __init__(self, pid_in: int, consumo_pct: float):
        self.pid = pid_in
        self.cpu_pct = consumo_pct


class MonitorSCADA:
    def __init__(self):
        self.__procesos: list[ProcesoSCADA] = []

    def agregar_proceso(self, procesos_obj: ProcesoSCADA) -> None:
        self.__procesos.append(procesos_obj)

    def obtener_carga_global(self) -> float:
        carga_total = 0.0
        for proceso in self.__procesos:
            carga_total += proceso.cpu_pct
        return carga_total
