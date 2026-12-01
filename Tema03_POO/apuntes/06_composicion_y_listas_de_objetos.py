##############################################################################
# 06 - COMPOSICIÓN Y LISTAS DE OBJETOS DENTRO DE UNA CLASE
##############################################################################
#
# ¿QUÉ ES ESTO Y POR QUÉ SE USA?
# Hasta ahora guardabas datos simples dentro de un objeto (un texto, un número
# o una lista de números como en el manómetro).
#
# La COMPOSICIÓN consiste en que una clase "contenedora" guarde dentro de sí
# uno o varios OBJETOS completos fabricados a partir de otra clase.
#
# Analogía visual:
#   - Una MOCHILA (clase Mochila) guarda varios LIBROS (objetos de clase Libro).
#   - Un PALÉ (clase PalePaletizador) guarda varias CAJAS (objetos CajaEstandar).
#
# Cada Libro o Caja sigue teniendo sus propios atributos (título, peso, id...)
# y sus propios métodos dentro de la lista.
##############################################################################


# ============================================================================
# PASO 1: LA CLASE PEQUEÑA (El elemento que vamos a guardar)
# ============================================================================
class Libro:
    def __init__(self, titulo: str, paginas: int):
        self.titulo = titulo
        self.paginas = paginas

    def descripcion(self) -> str:
        return f"'{self.titulo}' ({self.paginas} págs.)"


# ============================================================================
# PASO 2: LA CLASE CONTENEDORA (La que guarda una lista de objetos Libro)
# ============================================================================
class Mochila:
    def __init__(self, propietario: str):
        self.propietario = propietario

        # --------------------------------------------------------------------
        # REGLA 1: ¿Dónde nace la lista? SIEMPRE dentro de __init__ con 'self.'
        # --------------------------------------------------------------------
        # ✅ BIEN: self.__libros: list[Libro] = []
        #    Así cada mochila tiene SU propia lista independiente que nace vacía.
        # ❌ MAL:  Poner __libros: list[Libro] fuera de __init__ (sería atributo
        #    de clase y todas las mochilas compartirían los mismos libros).
        self.__libros: list[Libro] = []

    # ------------------------------------------------------------------------
    # REGLA 2: ¿Cómo metemos un objeto en la lista? Con .append()
    # ------------------------------------------------------------------------
    # Fíjate en el parámetro: 'nuevo_libro: Libro' recibe un OBJETO entero.
    # ✅ BIEN: self.__libros.append(nuevo_libro)
    # ❌ MAL:  self.__libros = self.__libros.append(...) -> .append() devuelve None
    # ❌ MAL:  Mochila.meter_libro += nuevo_libro -> No puedes sumar al método
    def meter_libro(self, nuevo_libro: Libro) -> None:
        self.__libros.append(nuevo_libro)

    # ------------------------------------------------------------------------
    # REGLA 3: ¿Cómo sacamos datos de los objetos guardados? Con 'for' + '.'
    # ------------------------------------------------------------------------
    # ¡CLAVE ABSOLUTA!
    # Cuando recorres 'self.__libros' con un bucle 'for', cada elemento que
    # sale NO es un número ni un texto: es un OBJETO 'Libro' COMPLETO.
    # Por eso dentro del bucle usas el PUNTO (.) para leer sus atributos
    # o llamar a sus métodos: 'libro.paginas' o 'libro.descripcion()'.
    def contar_paginas_totales(self) -> int:
        total = 0
        for libro in self.__libros:
            total += libro.paginas  # <-- Accedemos al atributo con el punto (.)
        return total

    def mostrar_contenido(self) -> None:
        print(f"🎒 Mochila de {self.propietario} ({len(self.__libros)} libros):")
        for libro in self.__libros:
            # También podemos llamar a métodos del objeto guardado:
            print(f"   - {libro.descripcion()}")

    # Getter opcional de solo lectura (devuelve copia para proteger la original)
    @property
    def libros(self) -> list[Libro]:
        return self.__libros.copy()


##############################################################################
# PRUEBA VISUAL 1: EJEMPLO COTIDIANO (MOCHILA Y LIBROS)
##############################################################################
print("=== PRUEBA 1: MOCHILA CON LIBROS ===")

# 1. Primero fabricamos los objetos individuales (los libros)
libro_1 = Libro("Python para DAM", 320)
libro_2 = Libro("Bases de Datos SQL", 280)
libro_3 = Libro("Sistemas Informáticos", 410)

# 2. Fabricamos el contenedor (nace vacío)
mi_mochila = Mochila("Sergio")

# 3. Metemos los objetos dentro usando el método de la clase contenedora
mi_mochila.meter_libro(libro_1)
mi_mochila.meter_libro(libro_2)
mi_mochila.meter_libro(libro_3)

# 4. El contenedor recorre su lista interna y opera con los atributos de cada libro
mi_mochila.mostrar_contenido()
print(f"📚 Total de páginas cargadas: {mi_mochila.contar_paginas_totales()} págs.\n")


##############################################################################
# PRUEBA VISUAL 2: EJEMPLO INDUSTRIAL (COMO EL PROYECTO 13 DEL PALÉ)
##############################################################################
class CajaEstandar:
    def __init__(self, id_caja_in: str, peso_kg_val: float):
        self.id_caja = id_caja_in
        self.peso_kg = peso_kg_val


class PalePaletizador:
    def __init__(self):
        self.__cajas: list[CajaEstandar] = []

    def agregar_caja(self, caja_obj: CajaEstandar) -> None:
        self.__cajas.append(caja_obj)

    def calcular_peso_total_kg(self) -> float:
        peso_total = 0.0
        for caja in self.__cajas:
            peso_total += caja.peso_kg  # Sacamos .peso_kg de cada CajaEstandar
        return peso_total


print("=== PRUEBA 2: PALÉ CON CAJAS INDUSTRIALES ===")

# Fabricamos las cajas y las apilamos en el palé
pale = PalePaletizador()
pale.agregar_caja(CajaEstandar("CAJA-001", 12.5))
pale.agregar_caja(CajaEstandar("CAJA-002", 8.0))
pale.agregar_caja(CajaEstandar("CAJA-003", 15.25))

print(f"📦 Peso total del palé: {pale.calcular_peso_total_kg():.2f} kg")


##############################################################################
# RESUMEN / CHULETA RÁPIDA DE 3 PASOS PARA CUALQUIER EJERCICIO DE ESTE TIPO
##############################################################################
# 1. En __init__ del contenedor:
#       self.__lista_objetos: list[ClaseElemento] = []
#
# 2. En el método para añadir:
#       def agregar(self, obj: ClaseElemento) -> None:
#           self.__lista_objetos.append(obj)
#
# 3. En el método para calcular o recorrer:
#       for item in self.__lista_objetos:
#           # 'item' es un objeto ClaseElemento -> usa el punto: item.atributo
##############################################################################
