# Laboratorio de POO en Python · 40 proyectos

Índice temático de los ejercicios de POO e Ingeniería 4.0. Cada referencia **P01–P40** abre el código del proyecto o el archivo donde se aplica el concepto. Para seguir el recorrido completo, se recomienda empezar por `main.py` y continuar por el módulo que implementa el método.

[Apuntes y fichas de POO](../Tema00_Apuntes/03_POO/README.md) · [40 proyectos por número](#proyectos-por-número)

## Consulta rápida

| Concepto | Cuándo consultarlo | Ejemplo directo |
| --- | --- | --- |
| Getters y setters | Leer una propiedad desde fuera o validar antes de asignar. | [P02](p02_horno/digital_twin/horno.py) · [P01](p01_vibracion/iiot/vibracion.py) |
| Objeto como argumento | Se recibe un objeto para consultar datos, sin guardarlo. | [P37](p37_oee/evaluador_oee/calculo.py) |
| Composición | Se crea un componente dentro de `__init__` y se accede con puntos. | [P33](p33_twin/robot_twin/ensamblaje.py) · [P35](p35_vision/main.py) |
| Listas de objetos | Se guarda el objeto entero con `append()` y se recorren sus atributos. | [P13](p13_paletizado/celula/pale.py) |
| Contar, filtrar o limitar una lista | Contar elementos, contar solo los que cumplen una condición o controlar plazas. | [P36](p36_fleet/agv_fleet/flota.py) · [P39](p39_calidad/evaluacion_calidad/inspeccion.py) · [P40](p40_dock/estacion_carga/dock.py) |
| Herencia y sobrescritura | Se llama a `super().__init__()` o se redefine un método y se reutiliza el del padre. | [P17](p17_carretilla/logistica/carretilla.py) · [P18](p18_nomina_ot/rrhh_ot/personal.py) |
| Clases abstractas (`ABC`) | Se define un método obligatorio en el padre y se implementa en la hija. | [P25 · Contrato](p25_modbus/contratos_dev/interfaz_dev.py) · [P25 · Implementación](p25_modbus/protocolos/modbus.py) |
| Métodos especiales (*dunder*) | Se usa un operador o una función desde `main.py`. | [Tabla de operadores](#métodos-especiales-y-estáticos) |
| Paquetes y `main.py` | Separar clases, preparar entradas, llamar a métodos y mostrar el resultado. | [P13](p13_paletizado/main.py) · [Patrones de organización](#paquetes-y-entrada-de-datos) |

## Índice por conceptos

- [Encapsulación, atributos y propiedades](#encapsulación-atributos-y-propiedades)
- [Composición, colaboración y listas](#composición-colaboración-y-listas)
- [Herencia, sobrescritura y clases abstractas](#herencia-sobrescritura-y-clases-abstractas)
- [Métodos especiales y estáticos](#métodos-especiales-y-estáticos)
- [Bucles, acumuladores y contadores](#bucles-acumuladores-y-contadores)
- [Cadenas y biblioteca estándar](#cadenas-y-biblioteca-estándar)
- [Paquetes y entrada de datos](#paquetes-y-entrada-de-datos)

## Encapsulación, atributos y propiedades

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| Atributos públicos | [P05](p05_plc/), [P07](p07_3d/), [P09](p09_mqtt/), [P11](p11_variador/), [P13](p13_paletizado/), [P14](p14_cnc/), [P16](p16_scada_sys/), [P17](p17_carretilla/), [P18](p18_nomina_ot/), [P19](p19_plm/), [P20](p20_agv/), [P22](p22_opcua/), [P23](p23_caudal/), [P24](p24_contrato/), [P27](p27_potencia/), [P28](p28_cargas/), [P31](p31_rfid/), [P32](p32_str_repr/), [P33](p33_twin/), [P37](p37_oee/) | `self.atributo = valor` en `__init__`. |
| `@property` sin setter | [P02](p02_horno/digital_twin/horno.py), [P03](p03_amr/robotica/amr.py), [P06](p06_scada/ciberseguridad/terminal.py), [P08](p08_brazo/cinematica/articulacion.py) | Se lee `objeto.temperatura` o `objeto.intentos_fallidos` sin asignar desde fuera. |
| Setter con validación | [P01](p01_vibracion/iiot/vibracion.py), [P04](p04_energia/energia/contador.py) | P01 valida también el valor inicial porque `__init__` asigna a través de la propiedad. P04 valida al usar el setter, pero el constructor asigna directamente. |
| Estado interno: `_atributo` y `__atributo` | [P02](p02_horno/), [P04](p04_energia/), [P06](p06_scada/), [P08](p08_brazo/), [P10](p10_presion/), [P13](p13_paletizado/), [P14](p14_cnc/), [P15](p15_cripto/), [P16](p16_scada_sys/), [P21](p21_amort/), [P29](p29_recambios/), [P34](p34_correctivo/), [P36](p36_fleet/), [P38](p38_stdev/), [P39](p39_calidad/), [P40](p40_dock/) | Comparar el atributo de respaldo de una propiedad con las listas y los contadores internos. |
| Propiedad que devuelve una lista | [P10](p10_presion/presion/manometro.py), [P13](p13_paletizado/celula/pale.py), [P14](p14_cnc/cnc/mecanizado.py), [P38](p38_stdev/sensores_cal/sonda.py), [P40](p40_dock/estacion_carga/dock.py) | Sin setter no se puede reasignar la propiedad, pero sí modificar la lista devuelta. Estos proyectos devuelven la original; `.copy()` devolvería una copia superficial. |
| Atributo de clase e ID secuencial | [P12](p12_predictivo/mantenimiento/incidencia.py) | El contador se comparte entre instancias; el ID se guarda en cada una. |
| Parámetros con valor por defecto | [P02](p02_horno/), [P03](p03_amr/), [P04](p04_energia/), [P07](p07_3d/), [P11](p11_variador/), [P25](p25_modbus/), [P40](p40_dock/) | Ejemplos: tarifa en P04, pares de polos en P11, puerto en P25 y capacidad en P40. |

## Composición, colaboración y listas

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| Pasar un objeto para leer sus datos | [P01](p01_vibracion/diagnostico/analizador.py), [P07](p07_3d/tiempo/estimador.py), [P27](p27_potencia/evaluadores/comparador.py), [P31](p31_rfid/validacion_ot/lectura.py), [P37](p37_oee/evaluador_oee/calculo.py), [P38](p38_stdev/calibracion/evaluador.py) | El método recibe la instancia y consulta sus atributos; no la guarda. |
| Crear y guardar un componente | [P33](p33_twin/robot_twin/ensamblaje.py), [P35](p35_vision/inspec_vision/estacion.py) | El contenedor crea su servomotor o cámara en `__init__`; desde `main.py` se accede con `robot.servo_principal` o `estacion.camara`. |
| Lista privada de números | [P10](p10_presion/presion/manometro.py), [P38](p38_stdev/sensores_cal/sonda.py) | `list[float]`: se añaden presiones o temperaturas, no objetos. |
| Lista privada de objetos | [P13](p13_paletizado/), [P14](p14_cnc/), [P16](p16_scada_sys/), [P29](p29_recambios/), [P34](p34_correctivo/), [P36](p36_fleet/), [P39](p39_calidad/), [P40](p40_dock/) | El contenedor crea su lista en `__init__`; un método recibe el objeto y lo añade con `append()`. |
| Capacidad máxima | [P40](p40_dock/estacion_carga/dock.py) | Se consulta `len(self.__acoplados)` antes de añadir. El método devuelve `True` o `False` según haya sitio. |

## Herencia, sobrescritura y clases abstractas

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| Herencia y `super().__init__()` | [P17](p17_carretilla/), [P18](p18_nomina_ot/), [P19](p19_plm/), [P20](p20_agv/), [P21](p21_amort/), [P22](p22_opcua/), [P23](p23_caudal/) | P17 separa padre e hija en dos paquetes. P22 los define en el mismo módulo. [P24](p24_contrato/) hereda de una base vacía, sin llamar a `super()`. |
| Sobrescribir y reutilizar el cálculo del padre | [P18](p18_nomina_ot/rrhh_ot/personal.py), [P20](p20_agv/agv_transport/orden.py) | La hija redefine `calcular_sueldo()` o `calcular_coste()` y usa `super()` para sumar un suplemento. |
| Usar una propiedad heredada | [P21](p21_amort/celdas/robotica.py) | La hija lee y actualiza `self.valor_residual` mediante la propiedad definida en el padre. |
| Comprobar el tipo con `isinstance()` | [P22](p22_opcua/main.py) | El primer argumento es una instancia; el segundo, la clase base sin paréntesis. |
| `ABC` y `@abstractmethod` | [P25](p25_modbus/), [P26](p26_alarmas/), [P30](p30_scada_log/) | P25 separa contrato e implementación; P26 tiene dos variantes del mismo método; P30 muestra una clase abstracta con constructor. |
| Polimorfismo: mismo método, distinto resultado | [P26](p26_alarmas/sistema_alarmas/emisores.py) · [P26](p26_alarmas/main.py) | Ambas subclases implementan `disparar()`. El código actual las llama por separado; el enunciado propone recorrerlas con `for`. |

## Métodos especiales y estáticos

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| `@staticmethod` | [P11](p11_variador/variadores/calculo.py) · [P11](p11_variador/main.py) | `ConversorVariador.hz_a_rpm(...)` se llama desde la clase, sin `self`. |
| `__gt__` → `a > b` | [P27](p27_potencia/electromecanica/motor.py) · [comparador](p27_potencia/evaluadores/comparador.py) | El comparador usa el operador; Python llama a `__gt__`. |
| `__add__` → `a + b` | [P28](p28_cargas/electrotecnia/circuito.py) · [P28](p28_cargas/main.py) | La suma devuelve una nueva instancia de `CargaElectrica`. |
| `__len__` → `len(almacen)` | [P29](p29_recambios/almacenes/inventario_ot.py) · [P29](p29_recambios/main.py) | Se puede aplicar `len()` al contenedor. En P36, en cambio, un método normal cuenta la lista interna. |
| `__eq__` → `a == b` | [P31](p31_rfid/rfid/tag.py) · [validador](p31_rfid/validacion_ot/lectura.py) | Se comparan etiquetas por su código, no por identidad. |
| `__str__` y `__repr__` | [P32](p32_str_repr/celula_info/estado.py) · [P32](p32_str_repr/main.py) | Comparar lo que se imprime para lectura humana con la representación para inspección. |

## Bucles, acumuladores y contadores

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| Sumar atributos de los objetos | [P13](p13_paletizado/), [P14](p14_cnc/), [P16](p16_scada_sys/), [P34](p34_correctivo/) | `for` con `total += elemento.atributo`: peso, segundos, carga o coste. |
| Contar solo los que cumplen una condición | [P39](p39_calidad/evaluacion_calidad/inspeccion.py) | `for` + `if pieza.es_conforme` antes de calcular la nota. |
| Crear varios objetos desde `main.py` | [P39](p39_calidad/main.py), [P40](p40_dock/main.py) | `range(...)` genera una instancia por vuelta y la pasa al contenedor. |
| Convertir segundos a minutos y segundos | [P14](p14_cnc/cnc/mecanizado.py) | `// 60` para minutos enteros y `% 60` para los segundos restantes. |

## Cadenas y biblioteca estándar

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| Expresiones regulares (`re`) | [P09](p09_mqtt/parsers/mqtt_parser.py), [P15](p15_cripto/encriptacion/evaluador.py) | P09 separa `TOPIC=PAYLOAD`; P15 valida una cadena alfanumérica de 12 caracteres. |
| Media y desviación estándar (`statistics`) | [P10](p10_presion/presion/manometro.py), [P38](p38_stdev/calibracion/evaluador.py) | `mean()` para la media de presiones y `stdev()` para la desviación estándar muestral de temperaturas. |
| Fechas (`datetime`) | [P12](p12_predictivo/mantenimiento/incidencia.py) | `datetime.now().strftime(...)` da formato a la fecha. |
| Prefijos, recortes y extensiones | [P05](p05_plc/red/seguridad_ot.py), [P15](p15_cripto/enmascarado/mascara.py), [P30](p30_scada_log/reportes_scada/exportador.py) | P05 compara un prefijo mediante slicing; P15 recorta para enmascarar; P30 añade `.log`. |

## Paquetes y entrada de datos

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| Proyectos con una carpeta de módulos | [P02](p02_horno/), [P04](p04_energia/), [P06](p06_scada/), [P08](p08_brazo/), [P10](p10_presion/), [P12](p12_predictivo/), [P14](p14_cnc/), [P16](p16_scada_sys/), [P18](p18_nomina_ot/), [P20](p20_agv/), [P22](p22_opcua/), [P24](p24_contrato/), [P26](p26_alarmas/), [P28](p28_cargas/), [P30](p30_scada_log/), [P32](p32_str_repr/), [P34](p34_correctivo/), [P36](p36_fleet/), [P39](p39_calidad/) | P18 es una referencia para dos clases en un mismo módulo. Para copiar la estructura con `__init__.py`, se recomienda P18. |
| Proyectos con dos carpetas de módulos | [P01](p01_vibracion/), [P03](p03_amr/), [P05](p05_plc/), [P07](p07_3d/), [P09](p09_mqtt/), [P11](p11_variador/), [P13](p13_paletizado/), [P15](p15_cripto/), [P17](p17_carretilla/), [P19](p19_plm/), [P21](p21_amort/), [P23](p23_caudal/), [P25](p25_modbus/), [P27](p27_potencia/), [P29](p29_recambios/), [P31](p31_rfid/), [P33](p33_twin/), [P35](p35_vision/), [P37](p37_oee/), [P38](p38_stdev/), [P40](p40_dock/) | P17 muestra el import del padre en la hija; P33, el import del componente en el contenedor. |
| Entrada por terminal o por teclado | [P13](p13_paletizado/main.py) · [P39](p39_calidad/main.py) | Los 40 `main.py` usan `sys.argv` e `input()`. Buscar `ejecutar_aplicacion()` y `if __name__ == "__main__":`. |

## Proyectos por número

| Proyecto | Qué se practica | Entrada |
| --- | --- | --- |
| [P01](p01_vibracion/) · Sensor de vibración | Setter con validación; objeto pasado al analizador. | [main.py](p01_vibracion/main.py) |
| [P02](p02_horno/) · Gemelo digital de horno | Propiedad de solo lectura y actualización interna. | [main.py](p02_horno/main.py) |
| [P03](p03_amr/) · Robot AMR | Propiedad de batería y estimación con parámetro opcional. | [main.py](p03_amr/main.py) |
| [P04](p04_energia/) · Medidor de energía | Getter, setter y tarifa por defecto. | [main.py](p04_energia/main.py) |
| [P05](p05_plc/) · Validación de red PLC | Atributos públicos y comprobación de prefijo. | [main.py](p05_plc/main.py) |
| [P06](p06_scada/) · Acceso SCADA | Atributos privados y contador de intentos. | [main.py](p06_scada/main.py) |
| [P07](p07_3d/) · Impresión 3D | Objeto como argumento para calcular el tiempo. | [main.py](p07_3d/main.py) |
| [P08](p08_brazo/) · Brazo robótico | Propiedad de ángulo y comprobación de rango. | [main.py](p08_brazo/main.py) |
| [P09](p09_mqtt/) · Tramas MQTT | Expresión regular y devolución de una tupla. | [main.py](p09_mqtt/main.py) |
| [P10](p10_presion/) · Presión neumática | Lista de `float` y cálculo de la media. | [main.py](p10_presion/main.py) |
| [P11](p11_variador/) · Conversor Hz a RPM | Método estático y parámetro por defecto. | [main.py](p11_variador/main.py) |
| [P12](p12_predictivo/) · Mantenimiento predictivo | Contador de clase, ID y fecha con `datetime`. | [main.py](p12_predictivo/main.py) |
| [P13](p13_paletizado/) · Paletizado | Lista de cajas y suma de sus pesos. | [main.py](p13_paletizado/main.py) |
| [P14](p14_cnc/) · Lote CNC | Lista de operaciones y conversión de segundos. | [main.py](p14_cnc/main.py) |
| [P15](p15_cripto/) · Validación y enmascarado de hash | Expresión regular y slicing. | [main.py](p15_cripto/main.py) |
| [P16](p16_scada_sys/) · Monitor de carga SCADA | Lista de procesos y suma de consumo. | [main.py](p16_scada_sys/main.py) |
| [P17](p17_carretilla/) · Carretilla elevadora | Herencia entre paquetes y constructor con `super()`. | [main.py](p17_carretilla/main.py) |
| [P18](p18_nomina_ot/) · Nómina de ingeniería | Sobrescritura del salario con `super()`. | [main.py](p18_nomina_ot/main.py) |
| [P19](p19_plm/) · Catálogo de modelos CAD | Herencia entre paquetes y atributo adicional. | [main.py](p19_plm/main.py) |
| [P20](p20_agv/) · Envío AGV entre plantas | Sobrescritura del cálculo de coste. | [main.py](p20_agv/main.py) |
| [P21](p21_amort/) · Amortización de una célula | Propiedad heredada y actualización del valor residual. | [main.py](p21_amort/main.py) |
| [P22](p22_opcua/) · Driver OPC-UA | Herencia e inspección de tipo con `isinstance()`. | [main.py](p22_opcua/main.py) |
| [P23](p23_caudal/) · Monitor de caudal | Herencia y condición de alerta. | [main.py](p23_caudal/main.py) |
| [P24](p24_contrato/) · Contrato de mantenimiento | Herencia de una base vacía y cálculo de factura. | [main.py](p24_contrato/main.py) |
| [P25](p25_modbus/) · Pasarela industrial | Contrato abstracto e implementación Modbus en módulos distintos. | [main.py](p25_modbus/main.py) |
| [P26](p26_alarmas/) · Alarmas de planta | Dos implementaciones de un mismo método abstracto. | [main.py](p26_alarmas/main.py) |
| [P27](p27_potencia/) · Comparador de motores | `__gt__` y uso de `>` a través de otro método. | [main.py](p27_potencia/main.py) |
| [P28](p28_cargas/) · Suma de cargas eléctricas | `__add__` y creación de una instancia nueva. | [main.py](p28_cargas/main.py) |
| [P29](p29_recambios/) · Inventario de recambios | Lista privada y `__len__`. | [main.py](p29_recambios/main.py) |
| [P30](p30_scada_log/) · Reportes SCADA | Clase abstracta y generación de nombre `.log`. | [main.py](p30_scada_log/main.py) |
| [P31](p31_rfid/) · Comparación RFID | `__eq__` y uso de `==` a través de un validador. | [main.py](p31_rfid/main.py) |
| [P32](p32_str_repr/) · Información de una célula | `__str__` y `__repr__`. | [main.py](p32_str_repr/main.py) |
| [P33](p33_twin/) · Gemelo digital de robot | Composición: el robot construye su servomotor. | [main.py](p33_twin/main.py) |
| [P34](p34_correctivo/) · Mantenimiento correctivo | Lista de recambios y suma de costes. | [main.py](p34_correctivo/main.py) |
| [P35](p35_vision/) · Visión industrial 2D | Composición: la estación construye su cámara. | [main.py](p35_vision/main.py) |
| [P36](p36_fleet/) · Flota de AGV | Lista de robots y recuento con `len()`. | [main.py](p36_fleet/main.py) |
| [P37](p37_oee/) · Eficiencia OEE | Paso de un objeto al evaluador para leer sus métricas. | [main.py](p37_oee/main.py) |
| [P38](p38_stdev/) · Calibración térmica | Lista de muestras y desviación estándar con `stdev()`. | [main.py](p38_stdev/main.py) |
| [P39](p39_calidad/) · Inspección de piezas | Filtro con `for` e `if` y nota de conformidad. | [main.py](p39_calidad/main.py) |
| [P40](p40_dock/) · Estación de recarga AGV | Lista de robots, aforo máximo y retorno booleano. | [main.py](p40_dock/main.py) |
