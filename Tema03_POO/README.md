# Laboratorio de POO en Python · 45 proyectos

Índice temático de los ejercicios de POO e Ingeniería 4.0 para **consulta rápida**. Los enlaces llevan a las fichas teóricas, las carpetas de los proyectos o los archivos donde se aplica cada concepto.

[Apuntes y fichas de POO](../Tema00_Apuntes/03_POO/README.md) · [Errores típicos](#errores-típicos) · [45 proyectos por número](#proyectos-por-número) · [Pruebas rápidas P41–P45](#pruebas-rápidas-de-los-proyectos-41-a-45)

---

## Consulta rápida: fichas y código

| Concepto | Ficha teórica | Cuándo consultarlo | Ejemplo directo en código |
| --- | --- | --- | --- |
| Atributos de clase e ID secuencial | [Ficha 05](../Tema00_Apuntes/03_POO/fichas/05_atributos_de_clase.md) | Un ID se autoincrementa solo cada vez que se instancia un objeto. | [P12 · Incidencia](p12_predictivo/mantenimiento/incidencia.py) · [P41 · ID](p41_laser/celulas_soldadura/estacion_laser.py) |
| Getters y setters con validación | [Ficha 07](../Tema00_Apuntes/03_POO/fichas/07_getters_y_setters.md) | Leer una propiedad desde fuera o validar rangos (`ValueError`) antes de asignar. | [P02 · Solo lectura](p02_horno/digital_twin/horno.py) · [P01 · Validación](p01_vibracion/iiot/vibracion.py) · [P41 · Potencia](p41_laser/optica_laser/generador.py) |
| Objeto como argumento | [Ficha 23](../Tema00_Apuntes/03_POO/fichas/23_objetos_como_argumentos.md) | Se recibe un objeto en un método para consultar sus datos sin guardarlo. | [P37 · Cálculo OEE](p37_oee/evaluador_oee/calculo.py) |
| Composición estricta | [Ficha 19](../Tema00_Apuntes/03_POO/fichas/19_composicion.md) | El contenedor instancia el componente dentro de `__init__` y se navega con puntos. | [P33 · Robot Twin](p33_twin/robot_twin/ensamblaje.py) · [P35 · main.py](p35_vision/main.py) · [P41 · Generador integrado](p41_laser/celulas_soldadura/estacion_laser.py) |
| Listas privadas de objetos | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | Se inicializa `self.__lista = []` en `__init__`, se guarda con `append()` y se recorre. | [P13 · Paletizado](p13_paletizado/celula/pale.py) · [P42 · Hangar y copia](p42_auditoria/flota_drones/hangar.py) |
| Contar, filtrar o limitar una lista | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | Contar total, filtrar con `if` dentro de un `for` o limitar capacidad máxima (`bool`). | [P36 · Contar](p36_fleet/agv_fleet/flota.py) · [P39 · Filtrar](p39_calidad/evaluacion_calidad/inspeccion.py) · [P40 · Aforo](p40_dock/estacion_carga/dock.py) · [P42 · Recuento](p42_auditoria/auditoria/supervisor.py) |
| Herencia y sobrescritura | [Ficha 13](../Tema00_Apuntes/03_POO/fichas/13_herencia_simple.md) · [Ficha 14](../Tema00_Apuntes/03_POO/fichas/14_sobrescritura_de_metodos.md) | Se llama a `super().__init__()` o se redefine un método reutilizando el del padre. · [P43](p43_tarificacion/logistica_planta/transporte.py) | [P17 · Herencia](p17_carretilla/logistica/carretilla.py) · [P18 · Sobrescritura](p18_nomina_ot/rrhh_ot/personal.py) |
| Clases abstractas (`ABC`) y polimorfismo | [Ficha 17](../Tema00_Apuntes/03_POO/fichas/17_polimorfismo_y_duck_typing.md) · [Ficha 18](../Tema00_Apuntes/03_POO/fichas/18_abstraccion_y_clases_abstractas.md) | Se define un método obligatorio en el padre y se implementa en las hijas. | [P25 · Contrato](p25_modbus/contratos_dev/interfaz_dev.py) · [P25 · Modbus](p25_modbus/protocolos/modbus.py) · [P26 · Polimorfismo](p26_alarmas/sistema_alarmas/emisores.py) · [P44](p44_bus/contratos_iiot/dispositivo.py) |
| Métodos especiales (*dunder*) | [Ficha 11](../Tema00_Apuntes/03_POO/fichas/11_metodos_magicos_str_repr.md) · [Ficha 12](../Tema00_Apuntes/03_POO/fichas/12_sobrecarga_de_operadores.md) | Se usa un operador (`==`, `>`, `+`) o función (`len()`, `str()`) desde fuera. | [Tabla de operadores](#métodos-especiales-y-estáticos) |
| Paquetes y `main.py` | [Ficha 27](../Tema00_Apuntes/03_POO/fichas/27_paquetes_e_imports.md) | Separar clases en paquetes, preparar entradas (`sys.argv` / `input`) y ejecutar. | [P13 · main.py](p13_paletizado/main.py) · [Patrones de organización](#paquetes-y-entrada-de-datos) |

---

## Errores típicos

La tabla relaciona síntomas habituales de Python o del editor con la comprobación correspondiente.

| Síntoma o mensaje de error | Causa habitual | Solución rápida |
| --- | --- | --- |
| `RecursionError: maximum recursion depth exceeded` | El *getter* lee su propia propiedad o el *setter* le vuelve a asignar un valor. | Usar un atributo interno distinto de la propiedad: `return self._vibracion_rms` en el *getter* y `self._vibracion_rms = nuevo_valor` en el *setter*. Ver [P01](p01_vibracion/iiot/vibracion.py). |
| `AttributeError`: no se encuentra el atributo de la lista | La lista no se guardó en `self`, el nombre no coincide o `__init__` está mal escrito. | Comprobar que `__init__` contiene, por ejemplo, `self.__recambios = []` y que los métodos usan ese mismo nombre. Ver [P34](p34_correctivo/correctivos/orden.py). |
| `AttributeError` al leer `obj.__privado` desde otra clase o `main.py` | Un atributo con doble guion bajo inicial no se consulta desde fuera con ese nombre. | Exponer una propiedad o un método público. En [P38](p38_stdev/sensores_cal/sonda.py) se lee `sonda.muestras`. La propiedad devuelve la lista original; si no se quiere exponerla, se puede devolver `self.__muestras.copy()`. |
| Error de sintaxis en `return Clase.__cont += 1` | `+=` es una instrucción de asignación, no una expresión que pueda ir detrás de `return`. | Dentro de `__init__`, incrementar primero el contador de clase y después guardar el identificador de la instancia. Ver [P12](p12_predictivo/mantenimiento/incidencia.py). |
| El método devuelve `None` en lugar de `bool` o `str` | `append()` y `print()` devuelven `None`. | Si se espera un `bool`, añadir el objeto y devolver `True` por separado, como en [P40](p40_dock/estacion_carga/dock.py). Si se espera un texto, devolver el texto sin llamar a `print()` dentro de `return`. |
| El bucle `for` solo revisa el primer elemento | Un `return` dentro del bucle termina el método cuando se ejecuta. | Si se necesita contar o sumar todos los elementos, devolver el resultado después del bucle. Ver [P39](p39_calidad/evaluacion_calidad/inspeccion.py). |
| `AttributeError: 'float' object has no attribute 'copy'` | Se llamó a `.copy()` sobre un número. | Devolver el número directamente. En estas fichas, `.copy()` sirve para devolver una copia superficial de una lista cuando interesa proteger la original. |

---

## Índice por conceptos

- [Encapsulación, atributos y propiedades](#encapsulación-atributos-y-propiedades)
- [Composición, colaboración y listas](#composición-colaboración-y-listas)
- [Herencia, sobrescritura y clases abstractas](#herencia-sobrescritura-y-clases-abstractas)
- [Métodos especiales y estáticos](#métodos-especiales-y-estáticos)
- [Bucles, acumuladores y contadores](#bucles-acumuladores-y-contadores)
- [Cadenas y biblioteca estándar](#cadenas-y-biblioteca-estándar)
- [Paquetes y entrada de datos](#paquetes-y-entrada-de-datos)

## Encapsulación, atributos y propiedades

| Concepto | Ficha | Proyectos | Qué revisar |
| --- | --- | --- | --- |
| Atributos públicos | [Ficha 04](../Tema00_Apuntes/03_POO/fichas/04_atributos_de_instancia.md) | [P05](p05_plc/automatizacion/plc.py), [P07](p07_3d/fabricacion/impresora.py), [P09](p09_mqtt/mqtt/mensaje.py), [P11](p11_variador/variadores/calculo.py), [P13](p13_paletizado/embalaje/caja.py), [P14](p14_cnc/cnc/mecanizado.py), [P16](p16_scada_sys/scada_sys/monitor.py), [P17](p17_carretilla/logistica/carretilla.py), [P18](p18_nomina_ot/rrhh_ot/personal.py), [P19](p19_plm/piezas/ensamblaje.py), [P20](p20_agv/agv_transport/orden.py), [P22](p22_opcua/coms_opc/drivers.py), [P23](p23_caudal/fluidos/caudal.py), [P24](p24_contrato/contratos_ot/mantenimiento.py), [P27](p27_potencia/electromecanica/motor.py), [P28](p28_cargas/electrotecnia/circuito.py), [P31](p31_rfid/rfid/tag.py), [P32](p32_str_repr/celula_info/estado.py), [P33](p33_twin/robot_twin/ensamblaje.py), [P37](p37_oee/oee_data/metricas.py) | `self.atributo = valor` en `__init__`. |
| `@property` sin setter | [Ficha 07](../Tema00_Apuntes/03_POO/fichas/07_getters_y_setters.md) | [P02](p02_horno/digital_twin/horno.py), [P03](p03_amr/robotica/amr.py), [P06](p06_scada/ciberseguridad/terminal.py), [P08](p08_brazo/cinematica/articulacion.py) | Se lee `objeto.temperatura` o `objeto.intentos_fallidos` sin permitir modificación externa. |
| Setter con validación (`ValueError`) | [Ficha 07](../Tema00_Apuntes/03_POO/fichas/07_getters_y_setters.md) | [P01](p01_vibracion/iiot/vibracion.py), [P04](p04_energia/energia/contador.py) · [P41](p41_laser/optica_laser/generador.py) | P01 valida también el valor inicial porque `__init__` asigna a través de `self.vibracion_rms = ...`. |
| Estado interno: `_atributo` y `__atributo` | [Ficha 06](../Tema00_Apuntes/03_POO/fichas/06_encapsulacion.md) | [P02](p02_horno/digital_twin/horno.py), [P04](p04_energia/energia/contador.py), [P06](p06_scada/ciberseguridad/terminal.py), [P08](p08_brazo/cinematica/articulacion.py), [P10](p10_presion/presion/manometro.py), [P13](p13_paletizado/celula/pale.py), [P14](p14_cnc/cnc/mecanizado.py), [P15](p15_cripto/encriptacion/evaluador.py), [P16](p16_scada_sys/scada_sys/monitor.py), [P21](p21_amort/celdas/robotica.py), [P29](p29_recambios/almacenes/inventario_ot.py), [P34](p34_correctivo/correctivos/orden.py), [P36](p36_fleet/agv_fleet/flota.py), [P38](p38_stdev/sensores_cal/sonda.py), [P39](p39_calidad/evaluacion_calidad/inspeccion.py), [P40](p40_dock/estacion_carga/dock.py) | Atributos protegidos o privados para listas internas, contadores o respaldo de propiedades. |
| Propiedad que devuelve una lista | [Ficha 07](../Tema00_Apuntes/03_POO/fichas/07_getters_y_setters.md) | [P10](p10_presion/presion/manometro.py), [P13](p13_paletizado/celula/pale.py), [P14](p14_cnc/cnc/mecanizado.py), [P38](p38_stdev/sensores_cal/sonda.py), [P40](p40_dock/estacion_carga/dock.py) · [P42](p42_auditoria/flota_drones/hangar.py) | Expone la lista privada a otra clase o `main.py`. Usar `.copy()` evita que la modifiquen desde fuera. |
| Atributo de clase e ID secuencial | [Ficha 05](../Tema00_Apuntes/03_POO/fichas/05_atributos_de_clase.md) | [P12](p12_predictivo/mantenimiento/incidencia.py) · [P41](p41_laser/celulas_soldadura/estacion_laser.py) | El contador se comparte entre todas las instancias; se suma `+= 1` en `__init__` y se asigna a `self.id_...`. |
| Parámetros con valor por defecto | [Ficha 03](../Tema00_Apuntes/03_POO/fichas/03_constructor_y_self.md) | [P02](p02_horno/digital_twin/horno.py), [P03](p03_amr/robotica/amr.py), [P04](p04_energia/energia/contador.py), [P07](p07_3d/fabricacion/impresora.py), [P11](p11_variador/variadores/calculo.py), [P25](p25_modbus/protocolos/modbus.py), [P40](p40_dock/estacion_carga/dock.py) | Ejemplos: tarifa en P04, pares de polos en P11, puerto `502` en P25 y capacidad `8` en P40. |

## Composición, colaboración y listas

| Concepto | Ficha | Proyectos | Qué revisar |
| --- | --- | --- | --- |
| Pasar un objeto para leer sus datos | [Ficha 23](../Tema00_Apuntes/03_POO/fichas/23_objetos_como_argumentos.md) | [P01](p01_vibracion/diagnostico/analizador.py), [P07](p07_3d/tiempo/estimador.py), [P27](p27_potencia/evaluadores/comparador.py), [P31](p31_rfid/validacion_ot/lectura.py), [P37](p37_oee/evaluador_oee/calculo.py), [P38](p38_stdev/calibracion/evaluador.py) · [P42](p42_auditoria/auditoria/supervisor.py) | El método recibe la instancia externa como parámetro y consulta sus atributos; no la almacena. |
| Composición estricta (objeto dentro de otro) | [Ficha 19](../Tema00_Apuntes/03_POO/fichas/19_composicion.md) | [P33](p33_twin/robot_twin/ensamblaje.py), [P35](p35_vision/inspec_vision/estacion.py) · [P41](p41_laser/celulas_soldadura/estacion_laser.py) | El contenedor instancia su servomotor o cámara en `__init__`; desde `main.py` se navega con `robot.servo_principal.modelo`. |
| Lista privada de números (`list[float]`) | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | [P10](p10_presion/presion/manometro.py), [P38](p38_stdev/sensores_cal/sonda.py) | Se inicializa vacía en `__init__` y se añaden mediciones numéricas con `.append()`. |
| Lista privada de objetos (`list[Clase]`) | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | [P13](p13_paletizado/celula/pale.py), [P14](p14_cnc/cnc/mecanizado.py), [P16](p16_scada_sys/scada_sys/monitor.py), [P29](p29_recambios/almacenes/inventario_ot.py), [P34](p34_correctivo/correctivos/orden.py), [P36](p36_fleet/agv_fleet/flota.py), [P39](p39_calidad/evaluacion_calidad/inspeccion.py), [P40](p40_dock/estacion_carga/dock.py) · [P42](p42_auditoria/flota_drones/hangar.py) | El contenedor inicializa `self.__lista = []` en `__init__` (aunque el diagrama no lo indique) y añade objetos con `append()`. |
| Control de capacidad máxima en lista | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | [P40](p40_dock/estacion_carga/dock.py) | Se compara `len(self.__acoplados) < self.capacidad_max` antes de hacer `.append()` y se devuelve `True` o `False`. |

## Herencia, sobrescritura y clases abstractas

| Concepto | Ficha | Proyectos | Qué revisar |
| --- | --- | --- | --- |
| Herencia y `super().__init__()` | [Ficha 13](../Tema00_Apuntes/03_POO/fichas/13_herencia_simple.md) | [P17](p17_carretilla/logistica/carretilla.py), [P18](p18_nomina_ot/rrhh_ot/personal.py), [P19](p19_plm/piezas/ensamblaje.py), [P20](p20_agv/agv_transport/orden.py), [P21](p21_amort/celdas/robotica.py), [P22](p22_opcua/coms_opc/drivers.py), [P23](p23_caudal/fluidos/caudal.py) · [P43](p43_tarificacion/logistica_planta/transporte.py) | P17 separa padre e hija en dos paquetes. P22 los define en el mismo módulo. [P24](p24_contrato/contratos_ot/mantenimiento.py) hereda de una base vacía. |
| Sobrescribir y reutilizar el cálculo del padre | [Ficha 14](../Tema00_Apuntes/03_POO/fichas/14_sobrescritura_de_metodos.md) | [P18](p18_nomina_ot/rrhh_ot/personal.py), [P20](p20_agv/agv_transport/orden.py) · [P43](p43_tarificacion/logistica_planta/transporte.py) | La hija redefine `calcular_sueldo()` o `calcular_coste()` y llama a `super()` para sumar un suplemento. |
| Usar un atributo o propiedad heredada | [Ficha 13](../Tema00_Apuntes/03_POO/fichas/13_herencia_simple.md) | [P21](p21_amort/celdas/robotica.py) | La hija lee y actualiza el valor residual definido en la clase padre. |
| Comprobar el tipo con `isinstance()` | [Ficha 16](../Tema00_Apuntes/03_POO/fichas/16_inspeccion_de_tipos.md) | [P22](p22_opcua/main.py) · [P43](p43_tarificacion/main.py) | Primer argumento: instancia (`driver`); segundo argumento: clase base sin paréntesis (`DriverOPCUA`). |
| `ABC` y `@abstractmethod` | [Ficha 18](../Tema00_Apuntes/03_POO/fichas/18_abstraccion_y_clases_abstractas.md) | [P25](p25_modbus/contratos_dev/interfaz_dev.py), [P26](p26_alarmas/sistema_alarmas/emisores.py), [P30](p30_scada_log/reportes_scada/exportador.py) · [P44](p44_bus/contratos_iiot/dispositivo.py) | P25 separa contrato e implementación; P26 tiene dos variantes; P30 muestra una clase abstracta con constructor. |
| Polimorfismo: mismo método, distinto resultado | [Ficha 17](../Tema00_Apuntes/03_POO/fichas/17_polimorfismo_y_duck_typing.md) | [P26](p26_alarmas/sistema_alarmas/emisores.py) · [P26](p26_alarmas/main.py) · [P44](p44_bus/main.py) | Ambas subclases implementan `disparar()` y se pueden recorrer en una misma lista con un `for`. |

## Métodos especiales y estáticos

| Concepto | Ficha | Proyectos | Qué revisar |
| --- | --- | --- | --- |
| `@staticmethod` | [Ficha 09](../Tema00_Apuntes/03_POO/fichas/09_metodos_estaticos.md) | [P11](p11_variador/variadores/calculo.py) · [P11](p11_variador/main.py) | `ConversorVariador.hz_a_rpm(...)` se invoca directamente desde la clase, sin `self`. |
| `__gt__` → `a > b` | [Ficha 12](../Tema00_Apuntes/03_POO/fichas/12_sobrecarga_de_operadores.md) | [P27](p27_potencia/electromecanica/motor.py) · [comparador](p27_potencia/evaluadores/comparador.py) · [P45](p45_calibracion/metrologia/patron.py) | Se define `__gt__` en el modelo y se invoca con el operador `>` desde fuera. |
| `__add__` → `a + b` | [Ficha 12](../Tema00_Apuntes/03_POO/fichas/12_sobrecarga_de_operadores.md) | [P28](p28_cargas/electrotecnia/circuito.py) · [P28](p28_cargas/main.py) | La suma devuelve una **nueva instancia** de `CargaElectrica` con la suma de valores. |
| `__len__` → `len(almacen)` | [Ficha 12](../Tema00_Apuntes/03_POO/fichas/12_sobrecarga_de_operadores.md) | [P29](p29_recambios/almacenes/inventario_ot.py) · [P29](p29_recambios/main.py) · [P45](p45_calibracion/metrologia/patron.py) | Permite aplicar `len(objeto)` directamente al contenedor. En P36 se usa un método normal. |
| `__eq__` → `a == b` | [Ficha 12](../Tema00_Apuntes/03_POO/fichas/12_sobrecarga_de_operadores.md) | [P31](p31_rfid/rfid/tag.py) · [validador](p31_rfid/validacion_ot/lectura.py) · [P45](p45_calibracion/metrologia/patron.py) | Compara etiquetas por contenido (`codigo_epc`) usando `==` en lugar de identidad en memoria. |
| `__str__` y `__repr__` | [Ficha 11](../Tema00_Apuntes/03_POO/fichas/11_metodos_magicos_str_repr.md) | [P32](p32_str_repr/celula_info/estado.py) · [P32](p32_str_repr/main.py) · [P44 · `__str__`](p44_bus/contratos_iiot/dispositivo.py) | `__str__` para formato legible de usuario (`print(obj)`); `__repr__` para formato técnico (`repr(obj)`). |

## Bucles, acumuladores y contadores

| Concepto | Ficha | Proyectos | Qué revisar |
| --- | --- | --- | --- |
| Sumar atributos de los objetos | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | [P13](p13_paletizado/celula/pale.py), [P14](p14_cnc/cnc/mecanizado.py), [P16](p16_scada_sys/scada_sys/monitor.py), [P34](p34_correctivo/correctivos/orden.py) | `for` con `total += elemento.atributo`: peso, segundos, carga o coste. |
| Contar solo los que cumplen una condición | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | [P39](p39_calidad/evaluacion_calidad/inspeccion.py) · [P42](p42_auditoria/auditoria/supervisor.py) | `for` + `if pieza.es_conforme:` antes de calcular la nota escalada sobre `10.0`. |
| Crear varios objetos desde `main.py` | [Ficha 20](../Tema00_Apuntes/03_POO/fichas/20_listas_de_objetos.md) | [P39](p39_calidad/main.py), [P40](p40_dock/main.py) · [P42](p42_auditoria/main.py) | `for i in range(...)` genera instancias simuladas cuando la entrada por teclado es un número total. |
| Convertir segundos a minutos y segundos | — | [P14](p14_cnc/cnc/mecanizado.py) | `// 60` para minutos enteros y `% 60` para los segundos restantes. |

## Cadenas y biblioteca estándar

| Concepto | Proyectos | Qué revisar |
| --- | --- | --- |
| Expresiones regulares (`re`) | [P09](p09_mqtt/parsers/mqtt_parser.py), [P15](p15_cripto/encriptacion/evaluador.py) | P09 separa `TOPIC=PAYLOAD`; P15 valida una cadena alfanumérica de 12 caracteres. |
| Media y desviación estándar (`statistics`) | [P10](p10_presion/presion/manometro.py), [P38](p38_stdev/calibracion/evaluador.py) | `mean()` para la media de presiones y `stdev()` para la desviación estándar muestral de temperaturas. |
| Fechas (`datetime`) | [P12](p12_predictivo/mantenimiento/incidencia.py) | `datetime.now().strftime(...)` da formato a la fecha. |
| Prefijos, recortes y extensiones | [P05](p05_plc/red/seguridad_ot.py), [P15](p15_cripto/enmascarado/mascara.py), [P30](p30_scada_log/reportes_scada/exportador.py) | P05 compara un prefijo mediante slicing; P15 recorta para enmascarar; P30 añade `.log`. |

## Paquetes y entrada de datos

| Concepto | Ficha | Proyectos | Qué revisar |
| --- | --- | --- | --- |
| Proyectos con una carpeta de módulos | [Ficha 27](../Tema00_Apuntes/03_POO/fichas/27_paquetes_e_imports.md) | [P02](p02_horno/main.py), [P04](p04_energia/main.py), [P06](p06_scada/main.py), [P08](p08_brazo/main.py), [P10](p10_presion/main.py), [P12](p12_predictivo/main.py), [P14](p14_cnc/main.py), [P16](p16_scada_sys/main.py), [P18](p18_nomina_ot/main.py), [P20](p20_agv/main.py), [P22](p22_opcua/main.py), [P24](p24_contrato/main.py), [P26](p26_alarmas/main.py), [P28](p28_cargas/main.py), [P30](p30_scada_log/main.py), [P32](p32_str_repr/main.py), [P34](p34_correctivo/main.py), [P36](p36_fleet/main.py), [P39](p39_calidad/main.py) · [P43](p43_tarificacion/main.py), [P45](p45_calibracion/main.py) | P18 es una referencia para dos clases en un mismo módulo dentro de un paquete con `__init__.py`. |
| Proyectos con dos carpetas de módulos | [Ficha 27](../Tema00_Apuntes/03_POO/fichas/27_paquetes_e_imports.md) | [P01](p01_vibracion/main.py), [P03](p03_amr/main.py), [P05](p05_plc/main.py), [P07](p07_3d/main.py), [P09](p09_mqtt/main.py), [P11](p11_variador/main.py), [P13](p13_paletizado/main.py), [P15](p15_cripto/main.py), [P17](p17_carretilla/logistica/carretilla.py), [P19](p19_plm/main.py), [P21](p21_amort/main.py), [P23](p23_caudal/main.py), [P25](p25_modbus/main.py), [P27](p27_potencia/main.py), [P29](p29_recambios/main.py), [P31](p31_rfid/main.py), [P33](p33_twin/robot_twin/ensamblaje.py), [P35](p35_vision/main.py), [P37](p37_oee/main.py), [P38](p38_stdev/main.py), [P40](p40_dock/main.py) · [P41](p41_laser/main.py), [P42](p42_auditoria/main.py), [P44](p44_bus/main.py) | P17 muestra el import del padre en la hija; P33, el import del componente en el contenedor. |
| Entrada por terminal o por teclado | [Plantilla](../Tema00_Apuntes/03_POO/plantilla_de_proyecto.md) | [P13](p13_paletizado/main.py) · [P39](p39_calidad/main.py) | Los proyectos usan `sys.argv` e `input()` dentro de `ejecutar_aplicacion()` y cierran con `if __name__ == "__main__":`. |

## Proyectos por número

**Carpeta** muestra la estructura del proyecto; **`main.py`** abre directamente el archivo de entrada.

| Carpeta del proyecto | Qué se practica | Archivo de entrada |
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
| [P41](p41_laser/) · Célula de soldadura láser | Composición estricta, propiedad validada e ID secuencial. | [main.py](p41_laser/main.py) |
| [P42](p42_auditoria/) · Auditoría de baterías de drones | Lista privada, copia superficial y recuento por umbral. | [main.py](p42_auditoria/main.py) |
| [P43](p43_tarificacion/) · Tarifación de transporte logístico | Herencia, `super()`, sobrescritura e `isinstance()`. | [main.py](p43_tarificacion/main.py) |
| [P44](p44_bus/) · Bus de telemetría polimórfico | `ABC`, `__str__` y un solo bucle para dos tipos de actuador. | [main.py](p44_bus/main.py) |
| [P45](p45_calibracion/) · Lote de calibración y comparador | Comparación por espesor con `==` y `>`; tamaño con `len()`. | [main.py](p45_calibracion/main.py) |

## Pruebas rápidas de los proyectos 41 a 45

Los comandos se ejecutan **desde la raíz del repositorio**. Con `-m` se encuentran las importaciones que empiezan por `Tema03_POO`. Si se omiten los argumentos, el programa solicita los datos por teclado. En Windows, se puede sustituir `python3` por `py -3`.

| Proyecto | Comando | Resultado esperado |
| --- | --- | --- |
| P41 | `python3 -m Tema03_POO.p41_laser.main C1 1500` | Primera célula: ID 1 y 1500.0 W. |
| P42 | `python3 -m Tema03_POO.p42_auditoria.main 5 2` | 5 drones registrados y 3 aptos. |
| P43 | `python3 -m Tema03_POO.p43_tarificacion.main P1 100 -5` | Se reconoce como `PorteInterno` y el coste es 85.00 €. |
| P44 | `python3 -m Tema03_POO.p44_bus.main V1 60 B1 45` | Válvula al 60 % y bomba a 45.0 Hz. |
| P45 | `python3 -m Tema03_POO.p45_calibracion.main 2.5 2.5` | 2 galgas; iguales: `True`; primera mayor: `False`. |
