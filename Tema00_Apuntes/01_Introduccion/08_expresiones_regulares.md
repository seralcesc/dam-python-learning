# Expresiones regulares con re

[Índice general](../README.md) · [Índice del bloque](README.md)

Una expresión regular describe un patrón de texto. Sirve para validar un formato, extraer partes o sustituir coincidencias.

## Cómo funciona

Una búsqueda literal detecta exactamente lo escrito; una expresión regular permite encontrar variantes. Si los identificadores tienen formato `MOT-` seguido de una o más cifras, `MOT-\d+` describe tanto `MOT-01` como `MOT-102`.

- `r"…"` conserva la barra inversa para que el módulo `re` interprete `\d`.
- `\d` indica una cifra; `+` exige que lo anterior aparezca una o más veces.
- Los paréntesis del patrón crean grupos. El patrón de la trama separa el nombre y el valor; `groups()` devuelve ambos como texto. La conversión a `float` se hace después.

~~~python
import re

# Todas las llamadas de este bloque consultan el mismo texto de entrada.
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
# Se exige que toda la trama cumpla el formato, no solo una parte.
coincidencia = re.fullmatch(r"([^=]+)=([+-]?\d+(?:\.\d+)?)", trama)
if coincidencia:
    # Los dos grupos se asignan en el mismo orden en que aparecen en el patrón.
    ruta, valor = coincidencia.groups()
    print(ruta, float(valor))  # planta/linea1/temperatura 42.8
~~~

## Puntos clave

- `match()` empieza al principio, `search()` busca en cualquier posición y `fullmatch()` exige que coincida todo.
- `r"…"` conserva las barras del patrón; `\.` representa un punto literal.
- Si no hay coincidencia, se obtiene `None`: no se llama a `group()` sin comprobarlo.
- Para validar una IP real resulta preferible el módulo `ipaddress`; una expresión regular que solo cuente dígitos puede aceptar `999` como octeto.
