from abc import ABC, abstractmethod


class AlarmaPlanta(ABC):
    def __init__(self, zona_codigo: str):
        self.id_zona = zona_codigo

    @abstractmethod
    def disparar(self) -> str:
        pass


class SirenaFisica(AlarmaPlanta):
    def disparar(self) -> str:
        localizacion = self.id_zona
        return f"🚨 Sirena Física ZONA {localizacion} Activada"


class NotificacionSCADA(AlarmaPlanta):
    def disparar(self) -> str:
        return "💻 SCADA Evento Registrado"
