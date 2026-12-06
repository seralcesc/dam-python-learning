# Cadenas de texto

[Índice general](../README.md) · [Índice del bloque](README.md)

Una cadena es una secuencia inmutable de caracteres. Los métodos devuelven un resultado sin cambiar la cadena original.

```python
texto = "Python"
print(texto[0], texto[-1], texto[1:4], texto[::-1])  # P n yth nohtyP
print("th" in texto, texto.find("th"), texto.find("zz"))  # True 2 -1
print("*" * 4 + texto[-2:])  # ****on
```

## Separar y unir

```python
print("  hola   mundo ".split())  # ['hola', 'mundo']
print("fresa,melón,sandía".split(","))  # ['fresa', 'melón', 'sandía']
print("uno-dos-tres-cuatro".split("-", 2))  # ['uno', 'dos', 'tres-cuatro']
ruta, separador, dato = "planta/temperatura=42.8".partition("=")
print(ruta, separador, float(dato))  # planta/temperatura = 42.8
print("/".join(["2026", "03", "25"]))  # 2026/03/25
```

## Limpiar, sustituir y comprobar

```python
print(repr("  Hola  ".strip()))   # 'Hola'
print(repr("  Hola  ".lstrip()))  # 'Hola  '
print(repr("  Hola  ".rstrip()))  # '  Hola'
print("x-x-x".replace("x", "y", 1))  # y-x-x
print("foto.jpg".startswith("foto"))  # True
print("informe.PDF".lower().endswith((".pdf", ".txt")))  # True
```

## Puntos clave

- `split()` devuelve una lista.
- `partition()` devuelve tres partes y deja el separador vacío si no existe.
- `join()` espera elementos de tipo `str`.
- Para patrones más complejos, véase [expresiones regulares](08_expresiones_regulares.md).
