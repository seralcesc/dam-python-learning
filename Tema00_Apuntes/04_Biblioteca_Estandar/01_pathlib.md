# Rutas con pathlib

[Índice general](../README.md) · [Índice del bloque](README.md)

`Path` representa una ruta. El operador `/` une tramos, y una ruta relativa parte del directorio de trabajo si no se ancla de otra forma.

```python
from pathlib import Path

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
    salida.mkdir(parents=True, exist_ok=True)
    archivo = salida / "info.txt"
    archivo.touch()
    print(archivo.exists(), archivo.is_file(), salida.is_dir())  # True True True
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
