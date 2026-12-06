# Archivos, os, shutil y zipfile

[Índice general](../README.md) · [Índice del bloque](README.md)

`os` permite consultar y recorrer el sistema de archivos. `shutil` agrupa operaciones de alto nivel, como copiar o crear un archivo comprimido; `zipfile` permite elegir qué se incluye y con qué nombre.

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

    with nota.open("w", encoding="utf-8") as archivo:
        archivo.write("Apuntes")
    print(os.path.isfile(nota))  # True
    print(os.listdir(datos))    # ['nota.txt']
    print(nota.read_text(encoding="utf-8"))  # Apuntes

    make_archive(str(base / "copia"), "zip", root_dir=datos)
    with ZipFile(base / "selectivo.zip", "w") as zip_salida:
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

## Puntos clave

- La ruta del archivo en disco no es su nombre dentro del ZIP.
- `with` cierra ambos archivos automáticamente.
- Para construir y filtrar rutas también puede usarse [pathlib](01_pathlib.md).
