from electromecanica.motor import MotorTrifasico


class ComparadorElectrico:
    def es_mayor_potencia(
        self, motor_a: MotorTrifasico, motor_b: MotorTrifasico
    ) -> bool:
        return motor_a > motor_b
