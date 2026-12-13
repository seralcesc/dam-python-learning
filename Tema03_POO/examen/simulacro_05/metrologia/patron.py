class GalgaCalibracion:
    def __init__(self, codigo: str, espesor_mm: float) -> None:
        self.codigo = codigo
        self.espesor_mm = espesor_mm

    def __eq__(self, otra: object) -> bool:
        if not isinstance(otra, GalgaCalibracion):
            return False
        return self.espesor_mm == otra.espesor_mm

    def __gt__(self, otra: "GalgaCalibracion") -> bool:
        return self.espesor_mm > otra.espesor_mm


class MaletinGalgas:
    def __init__(self) -> None:
        self.__galgas: list[GalgaCalibracion] = []

    def guardar_galga(self, galga: GalgaCalibracion) -> None:
        self.__galgas.append(galga)

    def __len__(self) -> int:
        return len(self.__galgas)
