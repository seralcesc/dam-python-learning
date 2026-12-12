class ServomotorIndustrial:
    def __init__(self, mod_servo: str, valor_torque: float):
        self.modelo = mod_servo
        self.torque_nm = valor_torque
