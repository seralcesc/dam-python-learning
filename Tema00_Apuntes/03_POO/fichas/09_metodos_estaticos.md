# Métodos estáticos: @staticmethod

[Índice de POO](../README.md)

Un método estático vive dentro de una clase, pero Python no le pasa automáticamente ni la instancia (`self`) ni la clase (`cls`).

## Consulta rápida: self, cls o ninguno

| Tipo de método | Qué recibe automáticamente | Cuándo conviene |
| --- | --- | --- |
| De instancia | `self`, el objeto concreto. | Leer o cambiar sus propios datos. |
| De clase (`@classmethod`) | `cls`, la clase usada en la llamada. | Crear una instancia desde otro formato o trabajar con la clase. |
| Estático (`@staticmethod`) | Ninguno. | Operar solo con los argumentos recibidos, dentro de la clase por organización. |

## Cómo reconocerlo en un ejercicio

| Si el enunciado dice… | Qué hacer |
| --- | --- |
| «Validar un dato sin crear ningún objeto» | Puede ser `@staticmethod` si la operación pertenece a la clase. |
| «Usar los datos de este objeto» | Es un método de instancia: necesita `self`. |
| «Crear una instancia a partir de texto» | Suele encajar un [método de clase](10_metodos_de_clase.md) con `cls`. |

## Cómo hacerlo, paso a paso

1. Preguntar si la operación necesita la instancia (`self`), la clase (`cls`) o solo los datos que se le pasan.
2. Si solo necesita argumentos y el enunciado pide un estático, colocar `@staticmethod` encima de `def existencias_validas(unidades):` dentro de la clase.
3. Probar `Producto.existencias_validas(3)` sin construir ningún `Producto`.

## Ejemplo

**[Ejemplo ejecutable](../ejemplos/07_metodos_especiales_y_dunder.py)**: Bloque 1: se llama al conversor desde la clase, sin instanciarla.

```python
class Producto:
    @staticmethod
    def existencias_validas(unidades):
        return unidades >= 0

print(Producto.existencias_validas(3))
print(Producto.existencias_validas(-1))
```

Salida:

```text
True
False
```

## Si algo falla, qué revisar

| Lo que ocurre | Qué revisar |
| --- | --- |
| Se usa `self.unidades` pero `self` no existe. | Si se quiere leer el almacén de un producto concreto, quitar `@staticmethod`, añadir `self` y llamar desde esa instancia. |
| Falta un argumento al llamar a `Producto.existencias_validas(3)`. | Con `@staticmethod` Python no completa ni `self` ni `cls`; revisar si sobran en la firma. |
| No está claro si una función normal es estática. | Una función fuera de la clase no es un método. Un método con `self` sigue siendo de instancia aunque no utilice ese parámetro. |

**Comprobación rápida.** Probar un valor válido y otro inválido directamente desde la clase.

## Del enunciado a la llamada estática

En el **proyecto 11**, se lee la frecuencia y se invoca `ConversorVariador.hz_a_rpm(frecuencia.hz)` si se ha construido el objeto `FrecuenciaMotor`. El conversor recibe **el número**, no el objeto; no hace falta instanciar `ConversorVariador`. Omitir el segundo argumento usa la cantidad de pares de polos por defecto; pasarlo explícitamente cambia ese valor.
