from motores_ot.servo import ServomotorIndustrial


class RobotIndustrialTwin:
    def __init__(self, nom_robot: str, mod_servo: str, valor_torque: float):
        self.nombre = nom_robot
        self.servo_principal = ServomotorIndustrial(mod_servo, valor_torque)
