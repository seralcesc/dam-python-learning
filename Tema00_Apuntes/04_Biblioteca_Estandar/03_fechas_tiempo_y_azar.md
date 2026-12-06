# Fechas, tiempo, calendario y azar

[Índice general](../README.md) · [Índice del bloque](README.md)

`datetime` representa y calcula fechas; `time` permite pausar o medir; `calendar` ofrece operaciones de calendario; `random` genera valores seudoaleatorios.

## Cómo funciona

Una fecha escrita como texto no se puede tratar directamente como un intervalo de tiempo. Primero se interpreta mediante `strptime(texto, formato)`; el segundo argumento indica dónde buscar día, mes, año, hora y minutos. En este ejemplo `%d/%m/%Y %H:%M` coincide con `06/12/2026 09:00`.

- `timedelta(minutes=90)` construye una duración que se puede sumar a una fecha.
- `fin.strftime("%H:%M")` vuelve a producir texto; el argumento selecciona solo hora y minutos.
- `randint(1, 6)` recibe el mínimo y el máximo, ambos incluidos; la semilla de `Random(7)` ayuda a repetir un ejemplo, no es un límite del sorteo.

```python
from datetime import datetime, timedelta
from calendar import weekday
from random import Random

# El texto debe tener la misma distribución que el patrón de formato.
inicio = datetime.strptime("06/12/2026 09:00", "%d/%m/%Y %H:%M")
# Se suma una duración a una fecha y se obtiene otra fecha.
fin = inicio + timedelta(minutes=90)
print(fin.strftime("%H:%M"))  # 10:30
print((fin - inicio).total_seconds())  # 5400.0
print(weekday(2026, 12, 6))  # 6: domingo (lunes = 0).

azar = Random(7)
# El 1 y el 6 son los límites posibles del resultado.
dado = azar.randint(1, 6)
print(1 <= dado <= 6)  # True; ambos extremos están incluidos.
print(azar.choice(["A", "B"]) in ("A", "B"))  # True
```

## Pausar no es medir

- `time.sleep(0.5)` espera aproximadamente medio segundo; no calcula cuánto dura una operación.
- `time.perf_counter()` da una lectura de reloj para medir intervalos. Se toma una medida antes y otra después; la diferencia es la duración en segundos.
- `fecha.weekday()` usa `0` para lunes y `6` para domingo. `calendar.monthrange(año, mes)` devuelve el día de la semana del primer día y la cantidad total de días del mes.

## Puntos clave

- `strptime()` convierte texto en fecha.
- `strftime()` convierte fecha en texto.
- `time.sleep()` pausa la ejecución.
- `time.perf_counter()` permite medir la duración entre dos instantes.
- `random` no debe utilizarse para credenciales.
