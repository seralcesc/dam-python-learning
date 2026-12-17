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

[Índice de POO en el orden de clase](03_POO/README.md) · [Ejemplos ejecutables](03_POO/ejemplos/README.md)

| Si se busca… | Fichas de consulta |
| --- | --- |
| Definir clases y crear objetos | [Clases: cómo definir una clase](03_POO/fichas/01_clases.md) · [Objetos: cómo crear y usar una instancia](03_POO/fichas/02_objetos.md) · [Constructor de clase: inicialización con __init__ y self](03_POO/fichas/03_constructor_y_self.md) |
| Controlar el acceso a un atributo | [Encapsulación: atributos públicos, _internos y __privados](03_POO/fichas/06_encapsulacion.md) · [Getters y setters: leer y validar con @property](03_POO/fichas/07_getters_y_setters.md) · [Borrado de propiedades: @deleter](03_POO/fichas/08_borrado_de_propiedades_deleter.md) |
| Distinguir las formas de los métodos | [Métodos estáticos: @staticmethod](03_POO/fichas/09_metodos_estaticos.md) · [Métodos de clase: @classmethod y cls](03_POO/fichas/10_metodos_de_clase.md) · [Métodos mágicos: representación con __str__ y __repr__](03_POO/fichas/11_metodos_magicos_str_repr.md) |
| Diseñar clases relacionadas | [Herencia simple: clases padre e hijas y super()](03_POO/fichas/13_herencia_simple.md) · [Polimorfismo y duck typing: la misma llamada, distintas respuestas](03_POO/fichas/17_polimorfismo_y_duck_typing.md) · [Abstracción y clases abstractas: ABC y @abstractmethod](03_POO/fichas/18_abstraccion_y_clases_abstractas.md) · [Composición: un objeto contiene otro («tiene un»)](03_POO/fichas/19_composicion.md) |
| Trabajar con objetos y listas | [Listas de objetos: guardar, añadir, consultar y modificar elementos](03_POO/fichas/20_listas_de_objetos.md) · [Pasar objetos como argumentos a funciones o métodos](03_POO/fichas/23_objetos_como_argumentos.md) · [Listas como argumentos: modificar, reasignar o devolver una copia](03_POO/fichas/25_listas_como_argumentos.md) |
| Preparar la entrega | [Plantilla de proyecto](03_POO/plantilla_de_proyecto.md) · [Caso integrador: carrito con productos](03_POO/fichas/22_caso_integrador_carrito.md) |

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
- [Tema 03 · POO: 45 proyectos](../Tema03_POO/README.md)
