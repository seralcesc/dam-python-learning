class ItemPieza:
    def __init__(self, id_pieza_in: str, estado_ok: bool):
        self.id_pieza = id_pieza_in
        self.es_conforme = estado_ok


class EvaluadorLote:
    def __init__(self):
        self.__piezas: list[ItemPieza] = []

    def agregar_pieza(self, pieza_item: ItemPieza) -> None:
        self.__piezas.append(pieza_item)

    def evaluar_conformidad_global(self) -> float:
        contador = 0
        for pieza_item in self.__piezas:
            if pieza_item.es_conforme:
                contador += 1
        return (contador / len(self.__piezas)) * 10
