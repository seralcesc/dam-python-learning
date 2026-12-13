# Simulacros de examen · POO en Python

Guía temporal de consulta para los cinco simulacros. Se puede localizar un patrón en la tabla, abrir el módulo que lo implementa y consultar `main.py` para ver cómo se usa.

[Índice de los 40 proyectos](../README.md) · [Apuntes y fichas de POO](../../Tema00_Apuntes/03_POO/README.md)

## Consulta rápida

| Si el enunciado pide… | Simulacro | Dónde se ve en el código | Fichas |
| --- | --- | --- | --- |
| Crear un componente dentro del constructor, validar una propiedad o dar un ID consecutivo | **01 · Soldadura láser** | [Composición e ID](simulacro_01/celulas_soldadura/estacion_laser.py) · [Setter de potencia](simulacro_01/optica_laser/generador.py) | [19 · Composición](../../Tema00_Apuntes/03_POO/fichas/19_composicion.md) · [07 · Propiedades](../../Tema00_Apuntes/03_POO/fichas/07_getters_y_setters.md) · [05 · Atributos de clase](../../Tema00_Apuntes/03_POO/fichas/05_atributos_de_clase.md) |
| Guardar objetos en una lista privada, devolver una copia o contar los que cumplen una condición | **02 · Baterías de drones** | [Lista y copia](simulacro_02/flota_drones/hangar.py) · [Filtro y recuento](simulacro_02/auditoria/supervisor.py) | [20 · Listas de objetos](../../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) · [23 · Objetos como argumentos](../../Tema00_Apuntes/03_POO/fichas/23_objetos_como_argumentos.md) |
| Heredar, reutilizar un cálculo con `super()` o comprobar un tipo | **03 · Transporte logístico** | [Clase base e hija](simulacro_03/logistica_planta/transporte.py) · [Comprobación con `isinstance()`](simulacro_03/main.py) | [13 · Herencia](../../Tema00_Apuntes/03_POO/fichas/13_herencia_simple.md) · [14 · Sobrescritura](../../Tema00_Apuntes/03_POO/fichas/14_sobrescritura_de_metodos.md) · [16 · Inspección de tipos](../../Tema00_Apuntes/03_POO/fichas/16_inspeccion_de_tipos.md) |
| Definir un método abstracto y llamar al mismo método sobre objetos de distintas clases | **04 · Bus de telemetría** | [Contrato y `__str__`](simulacro_04/contratos_iiot/dispositivo.py) · [Clases hijas](simulacro_04/actuadores/campo.py) · [Bucle polimórfico](simulacro_04/main.py) | [18 · Clases abstractas](../../Tema00_Apuntes/03_POO/fichas/18_abstraccion_y_clases_abstractas.md) · [17 · Polimorfismo](../../Tema00_Apuntes/03_POO/fichas/17_polimorfismo_y_duck_typing.md) |
| Comparar dos objetos con `==` o `>`, o contar los elementos de un contenedor con `len()` | **05 · Lote de calibración** | [Definición de los métodos especiales](simulacro_05/metrologia/patron.py) · [Uso de los operadores](simulacro_05/main.py) | [12 · Sobrecarga de operadores](../../Tema00_Apuntes/03_POO/fichas/12_sobrecarga_de_operadores.md) |

## Qué hace cada simulacro

**01 · Célula de soldadura láser** · [Carpeta](simulacro_01/) · [`main.py`](simulacro_01/main.py)  
`main.py` crea solo la célula. La célula asigna un ID usando el contador compartido y crea su propio `GeneradorLaser`. El setter acepta potencias mayores que 0 y hasta 5000 W, incluido 5000. La lectura desde fuera se hace con `celula.laser.potencia_w`.

**02 · Auditoría de baterías de drones** · [Carpeta](simulacro_02/) · [`main.py`](simulacro_02/main.py)  
`main.py` crea y registra los drones. El hangar guarda los objetos y su propiedad devuelve una **copia superficial**: cambiar la lista devuelta no cambia la lista interna, pero los drones siguen siendo los mismos objetos. El supervisor recibe el hangar y cuenta los drones con **40 % o más** de batería. El `return` va después del bucle.

**03 · Tarifación de transporte logístico** · [Carpeta](simulacro_03/) · [`main.py`](simulacro_03/main.py)  
`PorteRefrigerado` reutiliza el constructor de `PorteInterno` con `super().__init__()` y añade la temperatura. En `calcular_coste()` reutiliza la tarifa base de **0,50 €/kg** y añade **35 €** bajo cero o **20 €** a partir de 0 °C. `isinstance(porte, PorteInterno)` devuelve `True` también para un porte refrigerado.

**04 · Bus de telemetría polimórfico** · [Carpeta](simulacro_04/) · [`main.py`](simulacro_04/main.py)  
`ActuadorBase` exige `ejecutar_maniobra()` y comparte `__str__()` para mostrar la etiqueta. La válvula y el variador implementan la maniobra de forma distinta. `main.py` pone ambas instancias en una `list[ActuadorBase]` y las recorre con **un solo `for`**, sin preguntar el tipo.

**05 · Lote de calibración y comparador** · [Carpeta](simulacro_05/) · [`main.py`](simulacro_05/main.py)  
Las galgas se comparan por **espesor**, no por código. La galga define `__eq__` y `__gt__`; el maletín define `__len__` sobre su lista privada. Desde `main.py` solo se escriben `galga_a == galga_b`, `galga_a > galga_b` y `len(maletin)`.

## Pruebas rápidas

Los comandos se ejecutan desde `Tema03_POO/examen/`. Sin argumentos, los cinco programas piden los datos por teclado.

| Simulacro | Comando de ejemplo | Resultado que se comprueba |
| --- | --- | --- |
| 01 | `python3 simulacro_01/main.py C1 1500` | Primera célula del proceso: **ID 1** y **1500.0 W**. |
| 02 | `python3 simulacro_02/main.py 5 2` | **5** drones registrados y **3** aptos. |
| 03 | `python3 simulacro_03/main.py P1 100 -5` | Es un `PorteInterno`: **True**. Coste: **85.00 €**. |
| 04 | `python3 simulacro_04/main.py V1 60 B1 45` | Una línea para la válvula al **60 %** y otra para la bomba a **45.0 Hz**. |
| 05 | `python3 simulacro_05/main.py 2.5 2.5` | **2** galgas; son iguales: **True**; la primera es mayor: **False**. |
