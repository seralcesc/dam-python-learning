# Guía de práctica: ejercicios 01–30

[Índice general](../README.md) · [Introducción](README.md) · [Enunciados y archivos de los ejercicios](../../Tema01_IntroduccionPython/README.md#relación-de-ejercicios)

La tabla enlaza los conceptos de cada bloque con los ejercicios. Las pistas ayudan a plantear la solución sin sustituir la práctica.

| Ejercicios | Fichas | Pista para practicar |
| --- | --- | --- |
| 01–05 | [Variables y entrada](01_variables_y_entrada.md), [números](02_operadores_y_numeros.md), [formato](03_formato_de_texto.md) | Identificar primero qué se lee y qué se calcula. En un desglose de tiempo, `//` aporta unidades completas y `%`, lo que sobra. En un descuento, conviene separar importe inicial, descuento y total. |
| 06–10 | [Cadenas](04_cadenas.md) | Probar cortes con una cadena corta. Para comprobar si aparece un texto basta `in`; para conocer la primera posición se usa `find()`, que devuelve `-1` si no lo encuentra. Para ocultar parte de un texto se combina un corte con caracteres de sustitución. |
| 11–15 | [Condicionales](05_condicionales_y_logica.md) | Probar valores justo antes, justo en y justo después de cada límite. Usar `elif` si solo debe elegirse una rama; separar los `if` si varias comprobaciones pueden cumplirse. |
| 16–20 | [Seguir un while](06_bucles_y_patrones.md#seguir-un-bucle-while-vuelta-a-vuelta) | Anotar qué cambia en cada vuelta: los intentos restantes, un número leído o la opción de un menú. En Collatz, la actualización depende de si el número es par o impar. |
| 21–25 | [Tabla del for](06_bucles_y_patrones.md#tabla-resumen-del-bucle-for) | Escribir primero los números que debe producir `range()`. En un factorial, el acumulador empieza en 1; en un dibujo de asteriscos, cada vuelta puede representar una fila. |
| 26–30 | [Patrones de bucles](06_bucles_y_patrones.md) | Decidir qué se necesita recordar: cuántos datos cumplen, cuánto suman, si apareció un caso o cuál es el extremo. Si se filtran datos, el denominador de la media cuenta solo los aceptados. |

## Tres casos para comprobar a mano

- **Subcadenas:** si se busca en la posición inicial, el resultado de `find()` es `0`, no `-1`. No se debe usar el resultado como si fuera un booleano.
- **Años bisiestos:** 1900 no fue bisiesto y 2000 sí. Estas dos pruebas obligan a tener en cuenta el caso de los siglos.
- **Patrones con divisores:** 1 no es primo; 9 no lo es porque tiene un divisor distinto de 1 y 9. En cambio, 6 es perfecto porque sus divisores propios suman `1 + 2 + 3 = 6`.
