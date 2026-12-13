# Atributos de clase: datos compartidos

[Índice de POO](../README.md)

Un atributo de clase se define en el cuerpo de la clase, fuera de los métodos. Puede leerse desde la clase y, si no hay un atributo de instancia con ese nombre, desde sus objetos.

## Cómo reconocerlo en un ejercicio

«Todos los vehículos de este ejemplo tienen cuatro ruedas» o «mantener un contador común de instancias».

## Cómo hacerlo, paso a paso

1. Definir el valor común en la clase: `ruedas = 4`.
2. Para consultar el valor común explícitamente, usar `Coche.ruedas`.
3. Para modificar el valor en toda la clase, asignar sobre la clase, no sobre una instancia concreta.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/03_atributos_instancia.py)**: Al modificar `Coche.impuesto_circulacion`, las dos instancias leen el nuevo valor.

```python
class Coche:
    ruedas = 4

a = Coche()
b = Coche()
a.ruedas = 3  # Crea un atributo en a; no cambia el valor común.
print(a.ruedas, b.ruedas, Coche.ruedas)

Coche.ruedas = 6  # Cambia el valor común, no el atributo propio de a.
print(a.ruedas, b.ruedas, Coche.ruedas)
```

Salida:

```text
3 4 4
3 6 6
```

## Qué conviene recordar

Después de `Coche.ruedas = 6`, el coche `a` sigue mostrando `3`: tiene su propio atributo `ruedas`. El coche `b` no tiene uno propio y pasa a mostrar el `6` de la clase.

Asignar `a.ruedas = ...` y mutar un objeto compartido como `a.lista.append(...)` no hacen lo mismo. La mutación de la lista compartida sí se observa desde otros objetos que lean esa misma lista.

## Del enunciado a un contador compartido

En el **proyecto 12**, el contador privado pertenece a la clase y el identificador pertenece a la incidencia. Al crear la primera, el contador pasa a 1 y se guarda el ID 1 en esa instancia; al crear la segunda, el contador pasa a 2 y el ID anterior sigue siendo 1. Se actualiza el contador en la clase y se guarda el identificador en `self`.
