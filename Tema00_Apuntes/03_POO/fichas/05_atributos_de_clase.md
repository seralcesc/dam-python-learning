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

```python
class Coche:
    ruedas = 4

a = Coche()
b = Coche()
a.ruedas = 3  # Crea un atributo en a; no cambia el valor común.
print(a.ruedas, b.ruedas, Coche.ruedas)
```

Salida:

```text
3 4 4
```

## Qué conviene recordar

Asignar `a.ruedas = ...` y mutar un objeto compartido como `a.lista.append(...)` no hacen lo mismo. La mutación de la lista compartida sí se observa desde otros objetos que lean esa misma lista.
