# COF-C03 Study Plan

Plan de estudio y labs para la certificación **Snowflake SnowPro Core (COF-C03)**. Plan de 4 semanas (04/01 – 29/01/2027), detallado en [PLAN.md](PLAN.md).

Usa el mismo método que [ccar-f-study](https://github.com/mbbau/ccar-f-study).

Dominios y pesos según la guía oficial del examen (actualizada el 20/02/2026):

| Dominio | Peso |
| --- | --- |
| D1 · Características y arquitectura de Snowflake AI Data Cloud | 31% |
| D2 · Gestión de cuentas y gobernanza de datos | 20% |
| D3 · Carga y descarga de datos y conectividad | 18% |
| D4 · Optimización del rendimiento, consultas y transformación | 21% |
| D5 · Colaboración de datos | 10% |

Formato: 100 preguntas (opción múltiple y selección múltiple), 115 minutos, corte 750/1000. Este dato sale de fuentes de terceros: confirmarlo al registrarse.

## Cómo se sigue

- Cada día de estudio es un **issue** con su checklist. Se cierra desde el commit: `git commit -m "lab carga con COPY INTO, closes #1"`.
- Cada semana es un **milestone**.
- Los **labels** `D1`…`D5` permiten filtrar por dominio.
- El estado del día a día está en [BACKLOG.md](BACKLOG.md) y los errores en [errores.md](errores.md).

## Estructura

```
PLAN.md            plan día por día y criterio para reservar el examen
scripts/           crea los issues a partir de PLAN.md
labs/              código de cada lab
lessons/           lecciones (skill teach)
reference/         fichas de repaso
learning-records/  registro de lo aprendido
notes/             apuntes
errores.md         hoja de errores de quizzes y simulacros
RESOURCES.md       fuentes, con links
recursos/          material local de terceros (no se publica)
```
