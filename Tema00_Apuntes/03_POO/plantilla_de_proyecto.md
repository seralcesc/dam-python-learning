# Preparar un proyecto de POO

[Índice general](../README.md) · [POO](README.md) · [Paquetes e imports](fichas/27_paquetes_e_imports.md)

**`main.py` lee los datos, crea los objetos, llama a los métodos y muestra el resultado.** Los métodos de las clases reciben los valores ya convertidos. En la guía de proyectos DAM, el bloque final llama a `ejecutar_aplicacion()`.

## Plantilla: teclado o argumentos de terminal

```python
import sys


def ejecutar_aplicacion():
    argumentos = sys.argv[1:]  # Excluye el nombre del archivo.

    if len(argumentos) == 2:
        nombre, cantidad_texto = argumentos
    elif len(argumentos) == 0:
        nombre = input("Nombre: ")
        cantidad_texto = input("Cantidad: ")
    else:
        print("Uso: python main.py [nombre cantidad]")
        return

    cantidad = int(cantidad_texto)
    # Aquí se crean los objetos y se llaman los métodos del ejercicio.
    print(f"{nombre}: {cantidad}")


if __name__ == "__main__":
    ejecutar_aplicacion()
```

- `python main.py Tornillos 3` toma los valores de la terminal.
- `python main.py` pide esos dos valores por teclado.
- Ambos caminos imprimen `Tornillos: 3` con los mismos datos. Con un número incorrecto de argumentos se muestra el uso. El ejemplo supone que el texto de la cantidad representa un entero.

## Lista de comprobación

- Se respetan los nombres de archivos, paquetes, clases y métodos del enunciado. Los paquetes llevan `__init__.py` cuando se exige.
- Se importa en cada archivo lo que utiliza. Las clases no importan `main.py` para pedir datos.
- Se elige qué se pasa en cada llamada: un valor, un objeto o una lista. El tipo anotado no sustituye la conversión.
- Si se exige validar también al crear un objeto, asignar mediante la propiedad reaprovecha el setter; con una propiedad de solo lectura se inicializa el atributo interno.
- Se prueban las dos formas de entrada desde la raíz y se compara la salida con el formato pedido.
