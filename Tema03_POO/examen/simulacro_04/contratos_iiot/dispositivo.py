from abc import ABC, abstractmethod


class ActuadorBase(ABC):
    def __init__(self, tag: str):
        self.tag = tag

    @abstractmethod
    def ejecutar_maniobra(self) -> str:
        pass

    def __str__(self) -> str:
        return f"[{self.tag}]"
