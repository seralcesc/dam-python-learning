class OcultarHash:
    def enmascarar(self, clave_raw: str) -> str:
        if len(clave_raw) <= 12:
            return clave_raw
        return f"{clave_raw[:4]}{'*' * (len(clave_raw) - 12)}{clave_raw[-3:]}"
