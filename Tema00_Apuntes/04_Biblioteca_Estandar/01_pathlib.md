# Rutas con pathlib

[Índice general](../README.md) · [Índice del bloque](README.md)

`Path` representa una ruta. El operador `/` une tramos, y una ruta relativa parte del directorio de trabajo si no se ancla de otra forma.

## Cómo funciona

Una ruta describe una ubicación; construirla no crea nada en el disco. En `Path("datos") / "informe.csv"`, `Path("datos")` construye la ruta de la carpeta y el operador `/` añade un tramo. `ruta.name`, `ruta.stem` y `ruta.suffix` leen partes de esa ruta sin abrir el archivo.

Para crear algo se llama a un método: `mkdir()` crea un directorio y `touch()` crea un archivo si no existe. En el ejemplo se usa un directorio temporal para que la práctica no cambie archivos personales.

```python
from pathlib import Path

# Solo se compone una ruta; el archivo todavía no tiene por qué existir.
ruta = Path("datos") / "informe.csv"
print(ruta.name, ruta.stem, ruta.suffix)  # informe.csv informe .csv
print(ruta.parent)                       # datos
print(Path.cwd().is_absolute(), Path.home().is_absolute())  # True True
```

## Crear, recorrer y limpiar

En `salida.mkdir(parents=True, exist_ok=True)`, `salida` es la carpeta que se quiere crear. `parents=True` permite crear también las carpetas intermedias que falten. `exist_ok=True` evita un error si la carpeta de destino ya existe.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as carpeta:
    salida = Path(carpeta) / "curso" / "practicas"
    # Los dos argumentos habilitan crear directorios intermedios y aceptar uno existente.
    salida.mkdir(parents=True, exist_ok=True)
    archivo = salida / "info.txt"
    # En la carpeta temporal se crea un archivo vacío.
    archivo.touch()
    print(archivo.exists(), archivo.is_file(), salida.is_dir())  # True True True
    # Primero se filtran rutas por extensión, después se extraen y ordenan sus nombres.
    print(sorted(p.name for p in salida.iterdir() if p.suffix == ".txt"))  # ['info.txt']
    archivo.unlink()
    salida.rmdir()
```

## Una ruta relativa no parte necesariamente del archivo .py

`Path("datos")` se interpreta desde el directorio de trabajo (`Path.cwd()`). Si el programa se ejecuta desde otra carpeta, puede buscar `datos` en un sitio distinto del esperado.

```python
from pathlib import Path

ruta_del_script = Path("proyecto") / "main.py"
print(Path("datos").as_posix())                    # datos
print((ruta_del_script.parent / "datos").as_posix())  # proyecto/datos
```

En un archivo `.py`, `Path(__file__).resolve().parent / "datos"` deja la ruta anclada junto al script, independientemente de dónde se lance.

## Puntos clave

- `unlink()` elimina archivos; `missing_ok=True` evita el error si no existen.
- `rmdir()` solo elimina carpetas vacías.
- `iterdir()` recorre un nivel sin garantizar el orden; `glob("*.txt")` filtra y `rglob("*.txt")` recorre subcarpetas.
- `ruta.parents` permite recorrer los antecesores sin depender de un bucle manual.
