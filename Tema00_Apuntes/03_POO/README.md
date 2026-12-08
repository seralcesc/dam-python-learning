# Programación orientada a objetos

[Índice general](../README.md) · [Proyectos del Tema 03](../../Tema03_POO/) · [Ejemplos ejecutables](ejemplos/README.md)

Las fichas siguen el orden de la Unidad 4 de clase. Cada ficha trata una duda concreta: qué pide el enunciado, cómo escribirlo, cuál es el resultado y qué errores son habituales.

## Consulta rápida para el examen

| Si el enunciado pide… | Ficha |
| --- | --- |
| `@abstractmethod` o `ABC` | [18 · Clases abstractas](fichas/18_abstraccion_y_clases_abstractas.md) |
| `isinstance()` o `issubclass()` | [16 · Inspección de tipos](fichas/16_inspeccion_de_tipos.md) |
| `super().__init__(...)` o redefinir un método heredado | [13 · Herencia simple](fichas/13_herencia_simple.md) o [14 · Sobrescritura](fichas/14_sobrescritura_de_metodos.md) |
| `@property` o `@atributo.setter` | [07 · Getters y setters](fichas/07_getters_y_setters.md) |
| Un método sin `self` ni `cls` | [09 · Métodos estáticos](fichas/09_metodos_estaticos.md) |
| «Tiene un motor» o un objeto contiene otro | [19 · Composición](fichas/19_composicion.md) |
| Modificar una lista que llega como argumento | [25 · Listas como argumentos](fichas/25_listas_como_argumentos.md) |
| `len(objeto)` | [12 · Métodos mágicos: `__len__`](fichas/12_sobrecarga_de_operadores.md#dar-longitud-a-un-objeto-con-__len__) |
| «Sin listas»: contar elementos y sumar sus valores | [26 · Acumuladores sin listas](fichas/26_acumuladores_sin_listas.md) |
| Importar el padre o la hija desde otra carpeta | [27 · Paquetes e imports](fichas/27_paquetes_e_imports.md) |

## Fichas en el orden de clase

### Clases, objetos y atributos · diapositivas 4–10

- [Clases: cómo definir una clase](fichas/01_clases.md)
- [Objetos: cómo crear y usar una instancia](fichas/02_objetos.md)
- [Constructor de clase: inicialización con __init__ y self](fichas/03_constructor_y_self.md)
- [Atributos de instancia: un valor propio por objeto](fichas/04_atributos_de_instancia.md)
- [Atributos de clase: datos compartidos](fichas/05_atributos_de_clase.md)

### Encapsulación y propiedades · diapositivas 11–15

- [Encapsulación: atributos públicos, _internos y __privados](fichas/06_encapsulacion.md)
- [Getters y setters: leer y validar con @property](fichas/07_getters_y_setters.md)
- [Borrado de propiedades: @deleter](fichas/08_borrado_de_propiedades_deleter.md)

### Métodos de clase, estáticos y mágicos · diapositivas 16–20

- [Métodos estáticos: @staticmethod](fichas/09_metodos_estaticos.md)
- [Métodos de clase: @classmethod y cls](fichas/10_metodos_de_clase.md)
- [Métodos mágicos: representación con __str__ y __repr__](fichas/11_metodos_magicos_str_repr.md)
- [Métodos mágicos: sobrecarga de operadores y `__len__`](fichas/12_sobrecarga_de_operadores.md)

### Herencia, inspección de tipos y polimorfismo · diapositivas 21–29

- [Herencia simple: clases padre e hijas y super()](fichas/13_herencia_simple.md)
- [Sobrescritura de métodos: overriding](fichas/14_sobrescritura_de_metodos.md)
- [Herencia múltiple y orden de búsqueda de métodos (MRO)](fichas/15_herencia_multiple_y_mro.md)
- [Inspección de tipos: isinstance() e issubclass()](fichas/16_inspeccion_de_tipos.md)
- [Polimorfismo y duck typing: la misma llamada, distintas respuestas](fichas/17_polimorfismo_y_duck_typing.md)

### Abstracción y clases abstractas · diapositivas 30–31

- [Abstracción y clases abstractas: ABC y @abstractmethod](fichas/18_abstraccion_y_clases_abstractas.md)

### Composición y buenas prácticas · diapositivas 32–34

- [Composición: un objeto contiene otro («tiene un»)](fichas/19_composicion.md)
- [Listas de objetos: guardar, añadir, consultar y modificar elementos](fichas/20_listas_de_objetos.md)
- [Principio de responsabilidad única: repartir el trabajo](fichas/21_responsabilidad_unica.md)

### Caso práctico integrador · diapositivas 35–37

- [Caso integrador: carrito con productos](fichas/22_caso_integrador_carrito.md)

## Complementos para los ejercicios

- [Pasar objetos como argumentos a funciones o métodos](fichas/23_objetos_como_argumentos.md)
- [Type hints: parámetros, listas y retorno](fichas/24_type_hints.md)
- [Listas como argumentos: modificar, reasignar o devolver una copia](fichas/25_listas_como_argumentos.md)
- [Contadores y acumuladores privados sin listas](fichas/26_acumuladores_sin_listas.md)
- [Paquetes e imports: clase padre, clase hija y main.py](fichas/27_paquetes_e_imports.md)
- [Plantilla de proyecto: entrada por teclado y argumentos de terminal](07_plantilla_de_proyecto.md)
- [Ejemplos ejecutables de POO](ejemplos/README.md)
