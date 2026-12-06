# Fechas, tiempo, calendario y azar

[Índice general](../README.md) · [Índice del bloque](README.md)

`datetime` representa y calcula fechas; `time` permite pausar o medir; `calendar` ofrece operaciones de calendario; `random` genera valores seudoaleatorios.

```python
from datetime import datetime, timedelta
from calendar import weekday
from random import Random

inicio = datetime.strptime("06/12/2026 09:00", "%d/%m/%Y %H:%M")
fin = inicio + timedelta(minutes=90)
print(fin.strftime("%H:%M"))  # 10:30
print((fin - inicio).total_seconds())  # 5400.0
print(weekday(2026, 12, 6))  # 6: domingo (lunes = 0).

azar = Random(7)
dado = azar.randint(1, 6)
print(1 <= dado <= 6)  # True; ambos extremos están incluidos.
print(azar.choice(["A", "B"]) in ("A", "B"))  # True
```

## Puntos clave

- `strptime()` convierte texto en fecha.
- `strftime()` convierte fecha en texto.
- `time.sleep()` pausa la ejecución.
- `time.perf_counter()` permite medir la duración entre dos instantes.
- `random` no debe utilizarse para credenciales.
