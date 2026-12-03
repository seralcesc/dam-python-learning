##############################################################################
# 09 - INSPECCIÓN DE TIPOS (isinstance / issubclass) Y POLIMORFISMO
##############################################################################
#
# ¿QUÉ VAS A DOMINAR EN ESTE ARCHIVO?
# 1. isinstance(obj, Clase)       -> Saber si un objeto pertenece a una clase
#                                    (o a cualquiera de sus clases hijas).
# 2. issubclass(Hija, Padre)      -> Saber si una clase hereda de otra.
# 3. Polimorfismo ("Muchas formas") -> Llamar al mismo método sobre objetos
#                                      distintos y que cada uno responda a su
#                                      manera.
# 4. Duck Typing ("Tipado del pato") -> El estilo propio de Python: no importa
#                                       de quién heredes, sino qué métodos
#                                       sabes ejecutar.
#
# Dale al Play en VS Code para ver todas las pruebas en consola.
##############################################################################


# ============================================================================
# BLOQUE 1: INSPECCIÓN DE TIPOS -> isinstance() E issubclass()
# ============================================================================
# Estas dos funciones integradas de Python devuelven siempre True o False.
#
# ¡CUIDADO CON NO CONFUNDIRLAS!
#   - isinstance(OBJETO, Clase)   -> El 1er argumento es una INSTANCIA (con ()).
#   - issubclass(Clase1, Clase2)  -> Los 2 argumentos son CLASES (sin ()).
# ============================================================================

class Vehiculo:
    pass


class Coche(Vehiculo):
    pass


class Bicicleta:
    pass


print("=== 1. PRUEBA DE isinstance() E issubclass() ===")
mi_coche = Coche()

# A) isinstance(objeto, Clase):
print("¿mi_coche es instancia de Coche?    ->", isinstance(mi_coche, Coche))      # True
print("¿mi_coche es instancia de Vehiculo? ->", isinstance(mi_coche, Vehiculo))   # True (porque Coche hereda de Vehiculo)
print("¿mi_coche es instancia de Bicicleta?->", isinstance(mi_coche, Bicicleta))  # False

# B) issubclass(ClaseHija, ClasePadre):
print("¿Coche es subclase de Vehiculo?     ->", issubclass(Coche, Vehiculo))      # True
print("¿Vehiculo es subclase de Coche?     ->", issubclass(Vehiculo, Coche))      # False (es al revés)
print("¿Bicicleta es subclase de Vehiculo? ->", issubclass(Bicicleta, Vehiculo))  # False
print()


# ============================================================================
# BLOQUE 2: POLIMORFISMO CLÁSICO (CON HERENCIA)
# ============================================================================
# ¿Qué significa "Polimorfismo"?
#   Viene del griego: "poli" (muchas) + "morfos" (formas).
#   Consiste en tener una lista o función que trabaja con objetos de DISTINTAS
#   clases hijas y llama al MISMO método en todos ellos (por ejemplo, .area()).
#   Cada objeto ejecuta su propia fórmula interna sin tener que llenar el
#   código de 'if tipo == "circulo": ... elif tipo == "cuadrado": ...'.
# ============================================================================

class Figura:
    def calcular_area(self) -> float:
        return 0.0


class Cuadrado(Figura):
    def __init__(self, lado: float):
        self.lado = lado

    def calcular_area(self) -> float:
        return self.lado * self.lado


class Rectangulo(Figura):
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return self.base * self.altura


class Triangulo(Figura):
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return (self.base * self.altura) / 2


print("=== 2. PRUEBA DE POLIMORFISMO ===")
# Metemos figuras distintas en la misma lista:
lienzo: list[Figura] = [
    Cuadrado(4.0),
    Rectangulo(5.0, 3.0),
    Triangulo(6.0, 4.0),
]

# El mismo comando 'figura.calcular_area()' adopta 3 formas distintas:
for figura in lienzo:
    nombre_clase = type(figura).__name__
    print(f"📐 {nombre_clase:10} -> Área = {figura.calcular_area():.2f}")
print()


# ============================================================================
# BLOQUE 3: DUCK TYPING ("TIPADO DEL PATO") EN PYTHON
# ============================================================================
# Regla famosa de Python:
#   "Si camina como un pato y grazna como un pato, entonces es un pato."
#
# ¿Qué significa en código?
#   En lenguajes como Java, para que dos clases funcionen juntas en una misma
#   función, están OBLIGADAS a heredar de un mismo Padre o interfaz.
#   En Python NO hace falta que tengan ningún parentesco: si dos clases
#   totalmente independientes tienen un método llamado .mover(), una función
#   puede usar ambas sin importar de dónde vengan.
# ============================================================================

class Patinete:
    def mover(self) -> None:
        print("🛴 Patinete: Rodando por el carril bici.")


class Barco:
    def mover(self) -> None:
        print("⛵ Barco: Navegando sobre las olas.")


class RobotAMR:
    def mover(self) -> None:
        print("🤖 Robot AMR: Desplazándose por el pasillo del almacén.")


# Fíjate que Patinete, Barco y RobotAMR NO heredan de ningún padre común.
# Aun así, esta función acepta cualquiera de los tres porque todos tienen .mover():
def iniciar_desplazamiento(transporte_obj) -> None:
    transporte_obj.mover()


print("=== 3. PRUEBA DE DUCK TYPING ===")
iniciar_desplazamiento(Patinete())
iniciar_desplazamiento(Barco())
iniciar_desplazamiento(RobotAMR())


##############################################################################
# CHULETA RÁPIDA DE RESUMEN
##############################################################################
# - isinstance(obj, Clase)   -> ¿El OBJETO viene de esa Clase (o una hija)?
# - issubclass(Hija, Padre)  -> ¿La CLASE Hija hereda de la CLASE Padre?
# - Polimorfismo             -> Mismo método (.calcular_area()) en distintas
#                               clases, cada una con su propia lógica.
# - Duck Typing              -> En Python basta con que el objeto tenga el
#                               método (.mover()), aunque no comparta Padre.
##############################################################################
