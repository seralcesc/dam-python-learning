import re


class EvaluadorHashOT:
    def __init__(self, key_original: str):
        self.__hash_key = key_original

    def evaluar_cumplimiento(self) -> str:
        patron = r"^[a-zA-Z0-9]{12}$"
        if re.fullmatch(patron, self.__hash_key):
            return "CUMPLE"
        return "NO_CUMPLE"
