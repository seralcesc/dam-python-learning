# Cadenas de texto

[Índice general](../README.md) · [Índice del bloque](README.md)

Una cadena es una secuencia inmutable de caracteres. Los métodos devuelven un resultado sin cambiar la cadena original.

## Cómo funciona

Los índices permiten extraer caracteres. En `texto[1:4]`, se empieza en la posición `1` y se avanza hasta **antes** de la `4`. Los corchetes seleccionan una parte; los paréntesis en `.find(...)` indican una llamada a un método.

- `"th" in texto` responde si aparece o no: devuelve un booleano.
- `texto.find("th")` devuelve la posición de la primera letra de la coincidencia; si no existe, devuelve `-1`.
- `texto.replace(antiguo, nuevo, limite)` busca el primer argumento, lo sustituye por el segundo y, si se indica el tercero, limita los cambios. Como la cadena es inmutable, el resultado se guarda en otra variable si hace falta conservarlo.

```python
texto = "Python"
# El índice cero apunta al primer carácter y el índice -1 al último.
print(texto[0], texto[-1], texto[1:4], texto[::-1])  # P n yth nohtyP
print("th" in texto, texto.find("th"), texto.find("zz"))  # True 2 -1
print("*" * 4 + texto[-2:])  # ****on
```

## Separar y unir

En `texto.split("-", 2)`, `texto` es la cadena que se divide, `"-"` indica por dónde se corta y `2` limita la operación a dos cortes. Por eso se obtienen hasta tres partes. En `"/".join(partes)`, la cadena que llama al método (`"/"`) es el separador; `partes` es la colección de cadenas que se unen.

```python
# Sin separador, split agrupa uno o más espacios como un solo corte.
print("  hola   mundo ".split())  # ['hola', 'mundo']
print("fresa,melón,sandía".split(","))  # ['fresa', 'melón', 'sandía']
print("uno-dos-tres-cuatro".split("-", 2))  # ['uno', 'dos', 'tres-cuatro']
# partition devuelve tres resultados; se asignan por orden.
ruta, separador, dato = "planta/temperatura=42.8".partition("=")
print(ruta, separador, float(dato))  # planta/temperatura = 42.8
print("/".join(["2026", "03", "25"]))  # 2026/03/25
```

## Limpiar, sustituir y comprobar

```python
print(repr("  Hola  ".strip()))   # 'Hola'
print(repr("  Hola  ".lstrip()))  # 'Hola  '
print(repr("  Hola  ".rstrip()))  # '  Hola'
# El último argumento limita el reemplazo a una sola aparición.
print("x-x-x".replace("x", "y", 1))  # y-x-x
print("foto.jpg".startswith("foto"))  # True
print("informe.PDF".lower().endswith((".pdf", ".txt")))  # True
```

## Separar todas las partes o solo la primera

`split("=")` corta en **cada** igual. `partition("=")` corta en el **primero** y conserva el resto. Resulta útil si el valor también puede contener ese signo.

```python
texto = "filtro=a=b"
print(texto.split("="))      # ['filtro', 'a', 'b']
print(texto.partition("=")) # ('filtro', '=', 'a=b')
print("filtro".partition("="))  # ('filtro', '', '')
```

El separador vacío permite distinguir un dato sin `=` de un valor que simplemente está vacío.

## Puntos clave

- `split()` devuelve una lista.
- `partition()` devuelve tres partes y deja el separador vacío si no existe.
- `join()` espera elementos de tipo `str`.
- Para patrones más complejos, véase [expresiones regulares](08_expresiones_regulares.md).
