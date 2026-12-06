# Elegir una función y leer su documentación

[Índice general](../README.md) · [Biblioteca estándar](README.md)

Una función incorporada, como `len()`, no necesita `import`. Una función de la biblioteca estándar, como `math.ceil()`, se usa después de importar su módulo. No se instala un paquete externo para usar estos módulos.

## De la necesidad a la llamada

| Necesidad | Herramienta | Qué devuelve |
| --- | --- | --- |
| Saber si una ruta es un directorio | `os.path.isdir("datos")` | `True` o `False`, según la ruta. |
| Pasar de texto a fecha y hora | `datetime.strptime(texto, formato)` | Un objeto `datetime`; el texto debe ajustarse al formato indicado. |
| Redondear unidades hacia arriba | `math.ceil(2.1)` | El entero `3`. |
| Elegir un entero entre dos límites incluidos | `random.randint(1, 6)` | Un entero entre 1 y 6. A diferencia de `range(1, 6)`, el 6 sí puede salir. |
| Incluir una carpeta completa en un ZIP | `shutil.make_archive("copia", "zip", root_dir="datos")` | La ruta del archivo creado, no un booleano. |

## Qué mirar en una firma

1. **Módulo y nombre:** se localiza la función en el [índice oficial de la biblioteca estándar](https://docs.python.org/es/3/library/index.html).
2. **Entradas:** se comprueba qué argumentos son obligatorios, cuáles tienen valor por defecto y si se pasan por posición o por nombre. Los símbolos `/` y `*` pueden separar clases de parámetros en la firma; no son valores que se copien en la llamada.
3. **Salida y efectos:** se distingue qué devuelve de lo que hace. Crear un archivo es un efecto; devolver su ruta es el resultado.
4. **Versión:** si la función no aparece en el equipo, se comprueba `python --version` y se consulta la documentación de esa versión.

`help(os.path.exists)` muestra ayuda sobre la función **sin ejecutarla**. `dir(os.path)` enumera nombres, pero no explica los argumentos. Ambas expresiones requieren haber ejecutado primero `import os`.
