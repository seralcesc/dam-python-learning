class MotorTrifasico:
    def __init__(self, nom_motor: str, kw_valor: float):
        self.id_motor = nom_motor
        self.potencia_kw = kw_valor

    def __gt__(self, motor_otro: "MotorTrifasico") -> bool:
        if not isinstance(motor_otro, MotorTrifasico):
            return NotImplemented
        return self.potencia_kw > motor_otro.potencia_kw
