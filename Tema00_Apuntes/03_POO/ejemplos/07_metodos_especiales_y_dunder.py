##############################################################################
# 07 - MÉTODOS ESPECIALES (@staticmethod, @classmethod) Y MÉTODOS MÁGICOS
##############################################################################
#
# ¿QUÉ VAS A DOMINAR EN ESTE ARCHIVO?
# 1. @staticmethod  -> Funciones de utilidad guardadas dentro de una clase.
# 2. @classmethod   -> Métodos que reciben la Clase ('cls') para crear
#                      constructores alternativos o tocar datos globales.
# 3. Métodos Mágicos (Dunder: __nombre__):
#    - Representación en texto: __str__ y __repr__
#    - Comparar objetos con signos (<, >, ==): __eq__, __lt__, __gt__
#    - Sumar o operar objetos con signos (+, -): __add__
#
# Dale al Play en VS Code para ver todos los ejemplos ejecutándose paso a paso.
##############################################################################


# ============================================================================
# BLOQUE 1: @staticmethod (MÉTODOS ESTÁTICOS)
# ============================================================================
# ¿Qué es?
#   Una función normal y corriente que metemos dentro de una clase por puro
#   orden (porque trata del mismo tema), pero que NO necesita leer ni tocar
#   ningún atributo de ningún objeto ('self') ni de la clase ('cls').
#
# Reglas de oro:
#   - Lleva @staticmethod justo encima del def.
#   - NO lleva 'self' ni 'cls' en los paréntesis.
#   - Se llama directamente usando el nombre de la Clase: Clase.metodo()
#     (NO hace falta fabricar un objeto con () antes).
# ============================================================================

class ConversorIndustrial:
    @staticmethod
    def celsius_a_fahrenheit(grados_c: float) -> float:
        # Fíjate: no usa 'self' por ningún sitio, solo opera con 'grados_c'
        return (grados_c * 9 / 5) + 32

    @staticmethod
    def es_voltaje_seguro(voltios: float) -> bool:
        return 210.0 <= voltios <= 240.0


print("=== 1. PRUEBA DE @staticmethod ===")
# Llamada directa sobre la Clase (sin instanciar ningún objeto):
temp_f = ConversorIndustrial.celsius_a_fahrenheit(25.0)
seguro = ConversorIndustrial.es_voltaje_seguro(230.0)
print(f"25.0 °C equivalen a {temp_f} °F")
print(f"¿230V es voltaje seguro?: {seguro}\n")


# ============================================================================
# BLOQUE 2: @classmethod (MÉTODOS DE CLASE Y CONSTRUCTORES ALTERNATIVOS)
# ============================================================================
# ¿Qué es?
#   Un método que recibe como primer parámetro la propia CLASE ('cls') en lugar
#   de un objeto concreto ('self').
#
# ¿Para qué se usa muchísimo en Python?
#   Para crear "CONSTRUCTORES ALTERNATIVOS" (fábricas).
#   Imagina que tu __init__ pide (nombre, edad), pero a veces solo tienes el
#   año de nacimiento o un texto separado por guiones ("ANA-1998").
#   Con @classmethod calculas los datos y llamas a cls(...) para fabricar el
#   objeto como si llamaras a Persona(...).
# ============================================================================

class Persona:
    def __init__(self, nom_persona: str, edad_persona: int):
        self.nombre = nom_persona
        self.edad = edad_persona

    # Constructor alternativo 1: a partir del año de nacimiento
    @classmethod
    def desde_anio_nacimiento(cls, nom_persona: str, anio_nac: int):
        edad_calculada = 2026 - anio_nac
        # 'cls(...)' es exactamente lo mismo que escribir 'Persona(...)'
        return cls(nom_persona, edad_calculada)

    # Constructor alternativo 2: a partir de una cadena "Nombre;Edad"
    @classmethod
    def desde_texto_csv(cls, linea_csv: str):
        partes = linea_csv.split(";")
        nombre = partes[0]
        edad = int(partes[1])
        return cls(nombre, edad)


print("=== 2. PRUEBA DE @classmethod (CONSTRUCTORES ALTERNATIVOS) ===")
# Forma normal (usa __init__):
p1 = Persona("Carlos", 22)

# Formas alternativas (usan @classmethod y por dentro llaman a __init__):
p2 = Persona.desde_anio_nacimiento("Elena", 2004)
p3 = Persona.desde_texto_csv("Sergio;43")

print(f"p1: {p1.nombre} tiene {p1.edad} años")
print(f"p2: {p2.nombre} tiene {p2.edad} años")
print(f"p3: {p3.nombre} tiene {p3.edad} años\n")


# ============================================================================
# BLOQUE 3: MÉTODOS MÁGICOS (DUNDER) DE REPRESENTACIÓN (__str__ y __repr__)
# ============================================================================
# ¿Por qué se llaman "Mágicos" o "Dunder" (Double UNDERscore)?
#   Porque empiezan y acaban con doble guion bajo (__metodo__) y Python los
#   dispara AUTOMÁTICAMENTE cuando usas funciones o símbolos estándar.
#   Tú NUNCA escribes objeto.__str__(); simplemente escribes print(objeto).
#
# Diferencia clave:
#   - __str__(self)  -> Texto bonito y legible para el USUARIO FINAL (print).
#   - __repr__(self) -> Texto técnico para PROGRAMADORES / depuración (listas).
# ============================================================================

class Producto:
    def __init__(self, nom_producto: str, precio_val: float):
        self.nombre = nom_producto
        self.precio = precio_val

    def __str__(self) -> str:
        # Se dispara solo al hacer print(p) o str(p)
        return f"🛒 {self.nombre} -> {self.precio:.2f} €"

    def __repr__(self) -> str:
        # Se dispara al imprimir una lista de productos o en consola interactiva
        return f"Producto(nombre='{self.nombre}', precio={self.precio})"


print("=== 3. PRUEBA DE __str__ Y __repr__ ===")
prod_1 = Producto("Teclado Mecánico", 49.99)
prod_2 = Producto("Ratón Óptico", 19.50)

# Al hacer print directo sobre el objeto, Python llama solo a __str__:
print(prod_1)

# Al imprimir una lista con varios objetos dentro, Python llama a __repr__:
carrito = [prod_1, prod_2]
print("Contenido técnico de la lista:", carrito, "\n")


# ============================================================================
# BLOQUE 4: SOBRECARGA DE OPERADORES DE COMPARACIÓN (__eq__, __lt__, __gt__)
# ============================================================================
# Si intentas hacer 'alumno1 < alumno2' en una clase normal, Python da error
# porque no sabe si quieres comparar nombres, edades o notas.
#
# Con estos métodos mágicos le enseñas a Python qué significa cada símbolo:
#   - a == b  --> ejecuta por dentro --> a.__eq__(b)   (Equal / Igual)
#   - a < b   --> ejecuta por dentro --> a.__lt__(b)   (Less Than / Menor que)
#   - a > b   --> ejecuta por dentro --> a.__gt__(b)   (Greater Than / Mayor que)
#   - a <= b  --> ejecuta por dentro --> a.__le__(b)   (Less or Equal)
#   - a >= b  --> ejecuta por dentro --> a.__ge__(b)   (Greater or Equal)
#
# ¡VENTAJA EXTRA! Si defines __lt__, Python ya sabe ordenar listas de tus
# objetos automáticamente usando sorted(lista) o lista.sort().
# ============================================================================

class Estudiante:
    def __init__(self, nom_estudiante: str, nota_final: float):
        self.nombre = nom_estudiante
        self.nota = nota_final

    def __eq__(self, otro_estudiante) -> bool:
        # Dos estudiantes se consideran "iguales" si tienen la misma nota
        return self.nota == otro_estudiante.nota

    def __lt__(self, otro_estudiante) -> bool:
        # Un estudiante es "menor" que otro si su nota es más baja
        return self.nota < otro_estudiante.nota

    def __gt__(self, otro_estudiante) -> bool:
        # Un estudiante es "mayor" que otro si su nota es más alta
        return self.nota > otro_estudiante.nota

    def __str__(self) -> str:
        return f"{self.nombre} ({self.nota})"


print("=== 4. PRUEBA DE COMPARACIÓN DE OBJETOS (==, <, >) ===")
e1 = Estudiante("Ana", 8.5)
e2 = Estudiante("Pedro", 9.0)
e3 = Estudiante("Lucía", 8.5)

print(f"¿{e1} < {e2}?  -> {e1 < e2}")    # Llama a e1.__lt__(e2) -> True
print(f"¿{e1} > {e2}?  -> {e1 > e2}")    # Llama a e1.__gt__(e2) -> False
print(f"¿{e1} == {e3}? -> {e1 == e3}")   # Llama a e1.__eq__(e3) -> True

# Bonus: como definimos __lt__, sorted() ya sabe ordenarlos de menor a mayor nota:
ranking = sorted([e2, e1, e3])
print("Ordenados por nota:", [str(e) for e in ranking], "\n")


# ============================================================================
# BLOQUE 5: SOBRECARGA DE OPERADORES MATEMÁTICOS (__add__, __sub__, __mul__)
# ============================================================================
# También podemos enseñar a Python a sumar (+) o restar (-) nuestros objetos:
#   - m1 + m2  --> ejecuta por dentro --> m1.__add__(m2)
#   - m1 - m2  --> ejecuta por dentro --> m1.__sub__(m2)
#
# ¡OJO AL DETALLE PRO!
# Cuando sumas dos Monederos (m1 + m2), lo correcto NO es modificar m1 ni m2,
# sino devolver un NUEVO objeto Monedero con la suma de ambos.
# ============================================================================

class Monedero:
    def __init__(self, cantidad_euros: float):
        self.euros = cantidad_euros

    def __add__(self, otro_monedero):
        # Suma el saldo de 'self' + el saldo de 'otro_monedero'
        # y fabrica un Monedero nuevo con el resultado:
        suma_total = self.euros + otro_monedero.euros
        return Monedero(suma_total)

    def __sub__(self, otro_monedero):
        resta_total = self.euros - otro_monedero.euros
        return Monedero(resta_total)

    def __str__(self) -> str:
        return f"Saldo: {self.euros:.2f} €"


print("=== 5. PRUEBA DE OPERADORES MATEMÁTICOS (+, -) ===")
m1 = Monedero(15.0)
m2 = Monedero(25.5)

# Al escribir m1 + m2, Python ejecuta m1.__add__(m2) y devuelve un Monedero nuevo
m3 = m1 + m2
print(f"m1 -> {m1}")
print(f"m2 -> {m2}")
print(f"m3 (m1 + m2) -> {m3}")

m4 = m2 - m1
print(f"m4 (m2 - m1) -> {m4}")


##############################################################################
# CHULETA VISUAL DE RESUMEN RÁPIDO
##############################################################################
# DECORADORES DE MÉTODO:
#   def metodo(self)         -> Usa datos del objeto concreto (instancia.metodo())
#   @classmethod def m(cls)  -> Usa la Clase / fábrica alternativa (Clase.m())
#   @staticmethod def m()    -> Función suelta ordenada en clase (Clase.m())
#
# MÉTODOS MÁGICOS (DUNDER) MÁS PREGUNTADOS EN EXAMEN:
#   __init__(self, ...)      -> Constructor al crear objeto: Clase(...)
#   __str__(self)            -> Texto bonito para el usuario: print(obj)
#   __repr__(self)           -> Texto técnico para desarrollador: [obj]
#   __eq__(self, otro)       -> Igualdad: obj1 == obj2
#   __lt__(self, otro)       -> Menor que: obj1 < obj2
#   __gt__(self, otro)       -> Mayor que: obj1 > obj2
#   __add__(self, otro)      -> Suma: obj1 + obj2 (devuelve un objeto nuevo)
##############################################################################
