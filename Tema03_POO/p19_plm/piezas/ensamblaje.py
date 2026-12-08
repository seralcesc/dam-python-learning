from plm.base_cad import ArchivoCAD


class EnsamblajeCAD(ArchivoCAD):
    def __init__(self, nom_archivo: str, ext_formato: str, num_piezas: int):
        super().__init__(nom_archivo, ext_formato)
        self.numero_componentes = num_piezas

    def obtener_ficha_plm(self) -> str:
        return f"📐 Archivo CAD: {self.nombre_archivo}.{self.formato} | Componentes: {self.numero_componentes} piezas"
