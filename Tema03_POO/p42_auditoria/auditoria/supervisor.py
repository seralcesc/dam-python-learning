from Tema03_POO.p42_auditoria.flota_drones.hangar import HangarDrones


class SupervisorVuelo:
    def contar_aptos_vuelo(
        self, hangar: HangarDrones, bateria_minima: float = 40.0
    ) -> int:
        contador = 0
        for dron in hangar.drones:
            if dron.bateria_pct >= bateria_minima:
                contador += 1
        return contador
