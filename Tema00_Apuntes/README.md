# Tema 00 · Apuntes de Python

Guía de Python para los ejercicios de DAM. Las fichas explican desde el principio qué resuelve cada herramienta, cómo se leen sus argumentos y cómo cambian los datos al ejecutar el código. Los bloques de puntos clave resumen lo esencial para una consulta posterior.

[Introducción](01_Introduccion/README.md) · [Programación modular](02_ProgramacionModular/README.md) · [Programación orientada a objetos](03_POO/README.md) · [Biblioteca estándar](04_Biblioteca_Estandar/README.md)

## Introducción

Tipos, operaciones, texto, control de flujo, listas, tuplas y patrones.

| Ficha | Contenido |
| --- | --- |
| [Variables, tipos y entrada](01_Introduccion/01_variables_y_entrada.md) | `input()`, `int()`, `float()`, `str()` |
| [Operadores y funciones numéricas](01_Introduccion/02_operadores_y_numeros.md) | `//`, `%`, `**`, `round()`, `divmod()` |
| [Formato de texto en Python](01_Introduccion/03_formato_de_texto.md) | f-strings, `.format()`, `%`, alineación y ceros |
| [Cadenas de texto](01_Introduccion/04_cadenas.md) | slicing, `split()`, `partition()`, `join()`, `strip()` |
| [Comparaciones, lógica y condicionales](01_Introduccion/05_condicionales_y_logica.md) | `if`, `elif`, `and`, `or`, `not` |
| [Bucles y patrones de resolución](01_Introduccion/06_bucles_y_patrones.md) | `for`, `while`, `range()`, centinela, media |
| [Listas](01_Introduccion/07_listas.md) | Acceso, cambios, `append()`, `insert()`, `extend()`, `remove()` y `pop()` |
| [Tuplas](01_Introduccion/08_tuplas.md) | Sintaxis, coma final, desempaquetado e inmutabilidad |
| [Diccionarios](01_Introduccion/09_diccionarios.md) | Claves y valores, `get()`, `items()`, recuentos |
| [Expresiones regulares con re](01_Introduccion/10_expresiones_regulares.md) | `re`, `search()`, `fullmatch()`, `groups()`, `sub()` |
| [Guía de práctica](01_Introduccion/11_guia_de_practica.md) | Pistas y comprobaciones para los ejercicios 01–30 |

## Programación modular

Funciones, importaciones y estructura de los proyectos.

| Ficha | Contenido |
| --- | --- |
| [Funciones](02_ProgramacionModular/01_funciones.md) | parámetros, valores por defecto, `return`, alcance |
| [Módulos, paquetes e importaciones](02_ProgramacionModular/02_modulos_paquetes_e_importaciones.md) | `main.py`, `__init__.py`, `import`, `from`, `as` |
| [Proyecto modular paso a paso](02_ProgramacionModular/03_proyecto_modular_paso_a_paso.md) | Ejemplo con varios archivos y un paquete |

## Programación orientada a objetos

Clases, propiedades, composición, herencia y polimorfismo.

| Ficha | Contenido |
| --- | --- |
| [Clases, objetos y atributos](03_POO/01_clases_y_atributos.md) | `__init__`, `self`, clase frente a instancia |
| [Encapsulación y propiedades](03_POO/02_encapsulacion_y_propiedades.md) | `_`, `__`, `@property`, setter |
| [Colaboración, tipos y organización](03_POO/03_colaboracion_y_tipos.md) | colaboración entre objetos y anotaciones de tipo |
| [Composición y listas de objetos](03_POO/04_composicion.md) | listas de objetos y estado de cada instancia |
| [Métodos de clase, estáticos y especiales](03_POO/05_metodos_de_clase_y_especiales.md) | `@classmethod`, `@staticmethod`, `__str__`, `__repr__` |
| [Herencia, polimorfismo y duck typing](03_POO/06_herencia_y_polimorfismo.md) | `super()`, MRO, `isinstance()`, duck typing |
| [Plantilla de proyecto](03_POO/07_plantilla_de_proyecto.md) | POO con entradas por consola y lista de comprobación |
| [Ejemplos ejecutables de POO](03_POO/ejemplos/README.md) | Nueve scripts para practicar |

## Biblioteca estándar

Rutas, archivos, ZIP, fechas, azar, matemáticas y procesos.

| Ficha | Contenido |
| --- | --- |
| [Rutas con pathlib](04_Biblioteca_Estandar/01_pathlib.md) | `Path`, `mkdir()`, `iterdir()`, `glob()` |
| [Archivos, os, shutil y zipfile](04_Biblioteca_Estandar/02_archivos_os_shutil_zipfile.md) | `open()`, `os.walk()`, `make_archive()`, `ZipFile` |
| [Fechas, tiempo, calendario y azar](04_Biblioteca_Estandar/03_fechas_tiempo_y_azar.md) | `datetime`, `time`, `calendar`, `random` |
| [Matemáticas, argumentos y procesos](04_Biblioteca_Estandar/04_matematicas_y_procesos.md) | `math`, `statistics`, `fractions`, `sys.argv`, `subprocess` |
| [Consultar la documentación](04_Biblioteca_Estandar/05_consultar_documentacion.md) | Encontrar una función y leer su firma |

## Ejercicios del repositorio

- [Tema 01 · Introducción](../Tema01_IntroduccionPython/README.md)
- [Tema 02 · Programación modular](../Tema02_ProgramacionModular/README.md)
- [Tema 03 · POO](../Tema03_POO/)
