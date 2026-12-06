# Formato de texto en Python

[Índice general](../README.md) · [Índice del bloque](README.md)

[Consulta rápida](#consulta-rápida) · [Ejemplo completo](#ejemplo-completo) · [Otros formatos de texto](#otros-formatos-de-texto) · [Errores frecuentes](#errores-frecuentes)

## Consulta rápida

**Para código nuevo, las f-strings suelen ser la opción más legible.** Se escribe `f` delante de las comillas y se insertan variables o expresiones entre llaves.

| Operación | Sintaxis | Resultado |
| --- | --- | --- |
| Insertar un valor | `f"{nombre}"` | `Irene` |
| Mostrar dos decimales | `f"{29.987:.2f}"` | `29.99` |
| Rellenar con ceros | `f"{3:02d}"` | `03` |
| Mostrar un porcentaje | `f"{0.845:.1%}"` | `84.5%` |
| Separar los miles con comas | `f"{123456789:,}"` | `123,456,789` |
| Alinear a la derecha | `f"{nombre:>10}"` | `│     Irene│` |
| Alinear a la izquierda | `f"{nombre:<10}"` | `│Irene     │` |
| Centrar | `f"{nombre:^10}"` | `│  Irene   │` |

Las barras marcan los bordes del campo; no las añade Python. `10` indica un **ancho mínimo total**, no diez espacios. Es la misma idea que el ancho en `%3d` de Java.

## Cómo funciona

Una f-string construye **texto** a partir de datos. En `f"{precio:.2f}"`, la `f` delante de la comilla activa la sustitución; `precio` es el dato; y lo que va después de los dos puntos indica cómo debe mostrarse.

- En `.2f`, el `2` indica dos posiciones decimales y `f` pide una representación decimal.
- En `02d`, `0` pide relleno con ceros, `2` fija el ancho mínimo y `d` indica un entero en base decimal.
- Las llaves también admiten cálculos: en `{unidades * precio:.2f}` primero se multiplica y después se formatea el resultado.

## Ejemplo completo

```python
unidades = 3
precio = 2.50
# El formato 02d solo cambia cómo se ve el entero; no lo convierte en el número 03.
print(f"Unidades: {unidades:02d} | Total: {unidades * precio:.2f} €")
# Unidades: 03 | Total: 7.50 €
```

## Otros formatos de texto

Los cuatro ejemplos producen el mismo mensaje. En código nuevo, la f-string suele ser la más fácil de leer.

```python
nombre = "Irene"
edad = 43
# Para concatenar texto, el entero debe convertirse a str.
print("Hola " + nombre + ", tienes " + str(edad) + " años.")  # Concatenación
# En el formato antiguo, cada marcador recibe un valor de la tupla en orden.
print("Hola %s, tienes %d años." % (nombre, edad))           # Operador %
print("Hola {}, tienes {} años.".format(nombre, edad))      # .format()
print(f"Hola {nombre}, tienes {edad} años.")                  # f-string
```

## Errores frecuentes

- Sin la `f`, las llaves se muestran literalmente.
- `:.2f` cambia **cómo se muestra** el número, no el valor almacenado.
- `:.1%` multiplica por 100 al mostrarlo. El valor de entrada es `0.845`, no `84.5`.
