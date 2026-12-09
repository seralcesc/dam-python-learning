from abc import ABC, abstractmethod


class DispositivoIndustrial(ABC):
    @abstractmethod
    def enviar_comando(self, orden_cmd: str) -> str:
        pass
