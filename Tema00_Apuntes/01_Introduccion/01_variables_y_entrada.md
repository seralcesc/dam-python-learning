# Variables, tipos y entrada

[Índice general](../README.md) · [Índice del bloque](README.md)

Una variable da nombre a un valor. Las líneas que empiezan por `#` son comentarios y no se ejecutan.

```python
unidades = 3            # int
precio = 2.50           # float
producto = "Cuaderno"   # str
disponible = True       # bool
unidades += 2           # 5
```

## Conversión de entradas

```python
codigo = "0012"         # Se conserva como texto: los ceros son significativos.
cantidad = int("12")    # 12
importe = float("2.5")  # 2.5
etiqueta = str(12)      # "12"
entero = int(12.9)      # 12: trunca hacia cero.
```

`input()` siempre devuelve texto. Una lectura de entero se escribe `int(input("Cantidad: "))`. `int("12.5")` y `float("2,5")` provocan `ValueError`.

```python
unidades = int("3")
precio = float("2.5")
total = unidades * precio
print(f"{total:.2f} €")  # 7.50 €
```

## Texto y número: el mismo dato, dos resultados

El operador `+` une cadenas, pero suma números. Por eso se convierte el texto de `input()` **antes** de hacer el cálculo.

```python
entrada = "3"
print(entrada + "2")        # 32: une dos textos.
print(int(entrada) + 2)     # 5: suma dos enteros.
```

Un código como `"003"` se deja como texto: convertirlo a entero elimina los ceros iniciales.

## Puntos clave

- El patrón **entrada → proceso → salida** separa lectura, cálculo y presentación.
- El [formato de texto](03_formato_de_texto.md) no altera el valor numérico.
