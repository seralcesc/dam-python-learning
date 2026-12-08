class IngenieroBase:
    def __init__(self, nom_persona: str, salario_base: float):
        self.nombre = nom_persona
        self.sueldo_base = salario_base

    def calcular_sueldo(self) -> float:
        return self.sueldo_base


class IngenieroRobotica(IngenieroBase):
    def __init__(
        self, nom_persona: str, salario_base: float, lenguaje_in: str
    ):
        super().__init__(nom_persona, salario_base)
        self.lenguaje_robot = lenguaje_in

    def calcular_sueldo(self) -> float:
        return super().calcular_sueldo() + 500.00
