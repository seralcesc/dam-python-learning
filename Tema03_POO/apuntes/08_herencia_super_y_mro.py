##############################################################################
# 08 - HERENCIA, super(), SOBRESCRITURA Y HERENCIA MÚLTIPLE (MRO)
##############################################################################
#
# ¿QUÉ VAS A DOMINAR EN ESTE ARCHIVO?
# 1. Herencia Simple       -> Reutilizar atributos y métodos de una Clase Padre.
# 2. Función super()       -> Llamar al constructor (__init__) o métodos del
#                             Padre sin repetir código.
# 3. Sobrescritura         -> Cambiar en la Clase Hija cómo funciona un método
#    (Overriding)             heredado del Padre.
# 4. Herencia Múltiple     -> Heredar de varias clases a la vez y entender el
#    y MRO                    orden de búsqueda (Method Resolution Order).
#
# Dale al Play en VS Code para ver todas las pruebas en consola.
##############################################################################


# ============================================================================
# BLOQUE 1: HERENCIA SIMPLE (CLASE PADRE -> CLASE HIJA)
# ============================================================================
# ¿Para qué sirve?
#   Para NO copiar y pegar el mismo código en varias clases parecidas.
#   Pones lo común en una Clase Padre (Base) y las Clases Hijas (Derivadas)
#   lo heredan automáticamente poniendo el Padre entre paréntesis:
#       class Hija(Padre):
# ============================================================================

class Vehiculo:  # Clase Padre / Base
    def __init__(self, marca: str):
        self.marca = marca
        self.en_marcha = False

    def arrancar(self) -> None:
        self.en_marcha = True
        print(f"🚗 El vehículo {self.marca} ha arrancado.")


class Moto(Vehiculo):  # Clase Hija: hereda __init__, self.marca y arrancar()
    def hacer_caballito(self) -> None:
        if self.en_marcha:
            print(f"🏍️ La moto {self.marca} está haciendo un caballito!")
        else:
            print(f"⚠️ Arranca primero la {self.marca} antes de hacer el caballito.")


print("=== 1. PRUEBA DE HERENCIA SIMPLE ===")
mi_moto = Moto("Yamaha")     # Usa el __init__ heredado de Vehiculo
mi_moto.arrancar()           # Usa el método arrancar() heredado de Vehiculo
mi_moto.hacer_caballito()    # Usa su propio método exclusivo de Moto
print()


# ============================================================================
# BLOQUE 2: LA FUNCIÓN super() (AMPLIAR EL CONSTRUCTOR DEL PADRE)
# ============================================================================
# ¿Qué problema resuelve super()?
#   Muchas veces la Clase Hija necesita guardar los datos del Padre Y ADEMÁS
#   algún dato propio nuevo (por ejemplo, un Empleado es una Persona con nombre
#   y DNI, pero además tiene un sueldo).
#
#   Con super().__init__(...) le dices a Python:
#   "Oye, que el Padre se encargue de guardar lo común, y yo debajo guardo
#   solo lo nuevo de esta clase hija".
#
# ¡OJO! Dentro de super().__init__(...) NO se pasa 'self', Python lo pone solo.
# ============================================================================

class Persona:
    def __init__(self, nom_persona: str, dni_persona: str):
        self.nombre = nom_persona
        self.dni = dni_persona

    def ficha_basica(self) -> str:
        return f"{self.nombre} (DNI: {self.dni})"


class Empleado(Persona):
    def __init__(self, nom_empleado: str, dni_empleado: str, sueldo_empleado: float):
        # 1. Delegamos en el Padre (Persona) lo que ya sabe hacer:
        super().__init__(nom_empleado, dni_empleado)
        # 2. Añadimos lo específico de Empleado:
        self.sueldo = sueldo_empleado

    def ficha_completa(self) -> str:
        # Podemos usar atributos heredados (self.nombre) y propios (self.sueldo)
        return f"👷 {self.ficha_basica()} | Sueldo: {self.sueldo:.2f} €"


print("=== 2. PRUEBA DE super() ===")
emp = Empleado("Juan", "12345678A", 2200.0)
print(emp.ficha_completa())
print()


# ============================================================================
# BLOQUE 3: SOBRESCRITURA DE MÉTODOS (OVERRIDING)
# ============================================================================
# ¿Qué es?
#   Cuando la Clase Hija define un método con EL MISMO NOMBRE que uno que ya
#   existía en el Padre, la versión de la Hija "tapa" (sobrescribe) a la del
#   Padre para adaptarse a su comportamiento específico.
# ============================================================================

class Animal:
    def __init__(self, nombre: str):
        self.nombre = nombre

    def emitir_sonido(self) -> None:
        print(f"{self.nombre}: Sonido genérico de animal...")


class Perro(Animal):
    # Sobrescribimos emitir_sonido() con el mismo nombre exacto:
    def emitir_sonido(self) -> None:
        print(f"🐶 {self.nombre}: ¡Guau! ¡Guau!")


class Gato(Animal):
    def emitir_sonido(self) -> None:
        print(f"🐱 {self.nombre}: ¡Miau!")


print("=== 3. PRUEBA DE SOBRESCRITURA (OVERRIDING) ===")
bicho = Animal("Criatura")
toby = Perro("Toby")
misi = Gato("Misi")

bicho.emitir_sonido()  # Ejecuta la versión de Animal
toby.emitir_sonido()   # Ejecuta la versión sobrescrita de Perro
misi.emitir_sonido()   # Ejecuta la versión sobrescrita de Gato
print()


# ============================================================================
# BLOQUE 4: HERENCIA MÚLTIPLE Y EL MRO (METHOD RESOLUTION ORDER)
# ============================================================================
# En Python una clase puede heredar de VARIAS clases padre separadas por comas:
#     class RelojDigital(Reloj, Calendario):
#
# ¿Y qué pasa si DOS padres tienen un método que se llama igual?
#   Python usa una regla estricta llamada MRO (Method Resolution Order):
#   1º Busca en la propia Clase Hija.
#   2º Busca en los Padres de IZQUIERDA A DERECHA según el orden del paréntesis.
#   3º Finalmente busca en la clase base universal 'object'.
# ============================================================================

class Reloj:
    def mostrar_hora(self) -> None:
        print("⏰ Hora actual: 12:00 PM")

    def info_sistema(self) -> None:
        print("ℹ️ Sistema de Relojería")


class Calendario:
    def mostrar_fecha(self) -> None:
        print("📅 Fecha actual: 01/12/2026")

    def info_sistema(self) -> None:
        print("ℹ️ Sistema de Calendario")


# Reloj está a la IZQUIERDA y Calendario a la DERECHA:
class RelojDigital(Reloj, Calendario):
    pass


print("=== 4. PRUEBA DE HERENCIA MÚLTIPLE Y MRO ===")
rd = RelojDigital()
rd.mostrar_hora()    # Heredado de Reloj
rd.mostrar_fecha()   # Heredado de Calendario

# Ambos padres tienen info_sistema(). ¿Cuál gana? El de la IZQUIERDA (Reloj):
rd.info_sistema()

# Puedes ver el orden exacto de búsqueda de cualquier clase usando .__mro__:
print("Orden MRO de RelojDigital:", [c.__name__ for c in RelojDigital.__mro__])


##############################################################################
# CHULETA RÁPIDA DE RESUMEN
##############################################################################
# - Herencia simple:      class Hija(Padre):
# - Llamar al padre:      super().__init__(arg1, arg2)   <-- ¡SIN 'self'!
# - Sobrescritura:        Volver a escribir def metodo_del_padre(self): en Hija
# - Herencia múltiple:    class Hija(PadreIzq, PadreDer):
# - Desempate (MRO):      Gana siempre el padre situado más a la IZQUIERDA.
##############################################################################
