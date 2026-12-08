# Preparar un proyecto de POO

[Índice general](../README.md) · [POO](README.md)

En los ejercicios que piden una entrada interactiva y otra desde terminal, `main.py` se ocupa de leer y convertir los datos. Las clases reciben los valores ya convertidos. Así pueden reutilizarse sin depender de cómo se inició el programa.

## Esqueleto de entrada

```python
import sys

def leer_datos():
    # sys.argv[0] es el nombre o la ruta del programa.
    if len(sys.argv) == 3:
        return sys.argv[1], int(sys.argv[2])

    nombre = input("Nombre: ")
    cantidad = int(input("Cantidad: "))
    return nombre, cantidad

if __name__ == "__main__":
    nombre, cantidad = leer_datos()
    print(f"{nombre}: {cantidad}")
```

`python main.py Tornillos 3` muestra `Tornillos: 3`. Si se ejecuta `python main.py` sin argumentos, se piden los mismos datos por teclado. Las dos entradas pasan por `int()` porque tanto `sys.argv` como `input()` entregan texto. Esta plantilla supone que se introducen datos válidos; no incluye todavía gestión de errores.

## Lista de comprobación

- Organizar los paquetes al lado del punto de entrada cuando así lo pida el enunciado. Las clases se importan desde `main.py`; no importan `main.py` para leer datos.
- Probar primero las clases por separado. Al pasar un objeto a otra clase, el método accede a sus datos como `objeto.atributo`; no hace falta pasar todos sus atributos uno por uno.
- Si un setter valida un atributo, asignar mediante la propiedad dentro de `__init__` permite aplicar la misma validación desde el inicio. En una propiedad de solo lectura, se inicializa directamente el atributo interno.
- Probar las dos formas de entrada y comparar la salida con el formato del enunciado.
