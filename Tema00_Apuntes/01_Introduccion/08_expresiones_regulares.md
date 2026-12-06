# Expresiones regulares con re

[Índice general](../README.md) · [Índice del bloque](README.md)

Una expresión regular describe un patrón de texto. Sirve para validar un formato, extraer partes o sustituir coincidencias.

~~~python
import re

texto = "Sensor MOT-01: 45.8; MOT-02: 51.2"
print(re.match(r"Sensor", texto).group())        # Sensor
print(re.search(r"MOT-\d+", texto).group())     # MOT-01
print(re.findall(r"MOT-\d+", texto))            # ['MOT-01', 'MOT-02']
print(re.sub(r"\d+\.\d+", "[DATO]", texto))      # Sensor MOT-01: [DATO]; MOT-02: [DATO]
~~~

En `re.search(patron, texto)`, el primer argumento describe **qué se busca** y el segundo indica **dónde se busca**. Si hay una coincidencia, `.group()` devuelve el trozo de texto encontrado. En `re.sub(patron, reemplazo, texto)`, el segundo argumento es el texto que ocupa el lugar de cada coincidencia.

## Validar y extraer

~~~python
import re

patron = r"[A-Z]{3}-[0-9]{2,3}"
print(bool(re.fullmatch(patron, "PLC-01")))     # True
print(bool(re.fullmatch(patron, "AMR-LOG-04"))) # False

trama = "planta/linea1/temperatura=42.8"
coincidencia = re.fullmatch(r"([^=]+)=([+-]?\d+(?:\.\d+)?)", trama)
if coincidencia:
    ruta, valor = coincidencia.groups()
    print(ruta, float(valor))  # planta/linea1/temperatura 42.8
~~~

## Puntos clave

- `match()` empieza al principio, `search()` busca en cualquier posición y `fullmatch()` exige que coincida todo.
- `r"…"` conserva las barras del patrón; `\.` representa un punto literal.
- Si no hay coincidencia, se obtiene `None`: no se llama a `group()` sin comprobarlo.
- Para validar una IP real resulta preferible el módulo `ipaddress`; una expresión regular que solo cuente dígitos puede aceptar `999` como octeto.
