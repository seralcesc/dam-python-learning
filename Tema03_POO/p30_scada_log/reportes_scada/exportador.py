from abc import ABC, abstractmethod


class FormateadorSCADA(ABC):
    def __init__(self, codigo_rep: str):
        self.id_reporte = codigo_rep

    @abstractmethod
    def generar_nombre(self) -> str:
        pass


class FormateadorLOG(FormateadorSCADA):
    def generar_nombre(self) -> str:
        return f"{self.id_reporte}.log"
