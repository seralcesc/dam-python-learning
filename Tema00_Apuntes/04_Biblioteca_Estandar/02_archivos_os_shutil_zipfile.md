# Archivos, os, shutil y zipfile

[Índice general](../README.md) · [Índice del bloque](README.md)

`os` permite consultar y recorrer el sistema de archivos. `shutil` agrupa operaciones de alto nivel, como copiar o crear un archivo comprimido; `zipfile` permite elegir qué se incluye y con qué nombre.

## Cómo funciona

Un archivo debe abrirse con un modo apropiado. En `nota.open("w", encoding="utf-8")`, `"w"` permite escribir y reemplaza el contenido si ya existía; `encoding` indica cómo se transforman los caracteres en bytes. El bloque `with` mantiene abierto el archivo hasta que acaba la sangría y lo cierra al salir.

Para crear un ZIP con una carpeta completa, `make_archive(nombre_base, "zip", root_dir=datos)` recibe el nombre de salida sin extensión, el formato y la carpeta de origen. Si se seleccionan archivos uno a uno, `ZipFile.write(archivo, arcname=nombre_interno)` permite decidir qué nombre encontrará quien abra el ZIP.

```python
import os
from pathlib import Path
from shutil import make_archive
from tempfile import TemporaryDirectory
from zipfile import ZipFile

with TemporaryDirectory() as temporal:
    base = Path(temporal)
    datos = base / "datos"
    datos.mkdir()
    nota = datos / "nota.txt"

    # El objeto abierto queda en archivo solo durante el bloque with.
    with nota.open("w", encoding="utf-8") as archivo:
        archivo.write("Apuntes")
    print(os.path.isfile(nota))  # True
    print(os.listdir(datos))    # ['nota.txt']
    print(nota.read_text(encoding="utf-8"))  # Apuntes

    # El ZIP se guarda fuera de datos, que es lo que se quiere comprimir.
    make_archive(str(base / "copia"), "zip", root_dir=datos)
    with ZipFile(base / "selectivo.zip", "w") as zip_salida:
        # nota identifica el archivo en disco; arcname indica el nombre dentro del ZIP.
        zip_salida.write(nota, arcname="lecturas/nota.txt")
    with ZipFile(base / "selectivo.zip", "r") as zip_entrada:
        print(zip_entrada.namelist())  # ['lecturas/nota.txt']
```

| Caso | Operación |
| --- | --- |
| Comprobar si existe, es archivo o carpeta | `os.path.exists()`, `isfile()`, `isdir()` |
| Listar un nivel o recorrer en profundidad | `os.listdir()` o `os.walk()` |
| Comprimir una carpeta completa | `shutil.make_archive()` |
| Controlar cada entrada | `ZipFile.write(..., arcname=...)` |

## Nombre en disco y nombre dentro del ZIP

`ZipFile(ruta, "w")` abre el ZIP indicado por `ruta` en modo escritura (`"w"`); `"r"` significa lectura. En `zip_salida.write(nota, arcname="lecturas/nota.txt")`, `nota` indica el archivo que se lee y `arcname` el nombre con el que aparece al abrir el ZIP.

- En disco: el ejemplo lee `datos/nota.txt`.
- Dentro del ZIP: `namelist()` devuelve `['lecturas/nota.txt']`.

Esto permite conservar la estructura que interesa para la entrega sin copiar al ZIP la ruta local completa.

## Elegir el modo de apertura

| Modo | En `open()` | En `ZipFile()` |
| --- | --- | --- |
| `"r"` | Lee un archivo existente. | Abre un ZIP existente para leerlo. |
| `"w"` | Crea el archivo o sustituye su contenido. | Crea un ZIP nuevo o sustituye el existente. |
| `"a"` | Añade datos al final del archivo. | Abre un ZIP para añadir miembros. |
| `"x"` | Crea el archivo solo si no existe. | Crea el ZIP solo si no existe. |

`os.listdir(ruta)` mira un solo nivel y devuelve nombres. `os.walk(ruta)` recorre también las subcarpetas y va entregando la ruta de cada nivel, sus directorios y sus archivos.

## Puntos clave

- La ruta del archivo en disco no es su nombre dentro del ZIP.
- `with` cierra ambos archivos automáticamente.
- Para construir y filtrar rutas también puede usarse [pathlib](01_pathlib.md).
