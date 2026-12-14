from abc import ABC, abstractmethod


class LuminariaInteligente(ABC):
    @abstractmethod
    def ajustar_brillo(self, porcentaje: int) -> str:
        pass
