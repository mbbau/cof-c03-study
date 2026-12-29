# Plan de estudio COF-C03

**4 semanas, lunes a viernes: 04/01 al 29/01/2027.** Entre 1 y 3 horas por día, apuntando a 2.
Examen: primera semana de febrero, solo si se cumple el go/no-go.

## Semana 1 · Arquitectura (D1, 31%)

| Día | Fecha | Objetivo de la guía | Temas | Lab |
| --- | --- | --- | --- | --- |
| 01 | lun 04/01 | 1.1, 1.2 | Diagnóstico de los 5 dominios. Las 3 capas, ediciones, Snowsight, CLI, VS Code | Activar la cuenta de prueba y recorrer Snowsight |
| 02 | mar 05/01 | 1.3 | Jerarquía organización → cuenta → base → esquema → objetos. Parámetros: jerarquía y prioridad | Crear base, esquema y objetos. Pisar un parámetro en cada nivel |
| 03 | mié 06/01 | 1.4 | Virtual warehouses: tipos, Gen 1 y Gen 2, Snowpark-optimized, políticas de escalado, scale up vs. scale out | Cambiar tamaño y auto-suspend |
| 04 | jue 07/01 | 1.5 | Micro-partitions, clustering, tipos de tabla (incluye Iceberg, externa y dinámica) y de vista | Comparar tabla permanente, transitoria y temporal |
| 05 | vie 08/01 | 1.6 | Notebooks, Streamlit, Snowpark, Cortex (funciones SQL, Search, Analyst), Snowflake ML. **Quiz D1** | Una función de Cortex desde SQL |

## Semana 2 · Gobernanza (D2, 20%) e ingesta (D3, 18%)

| Día | Fecha | Objetivo de la guía | Temas | Lab |
| --- | --- | --- | --- | --- |
| 06 | lun 11/01 | 2.1 | RBAC y DAC, roles del sistema, funcionales, de base y secundarios. MFA, SSO, OAuth, par de claves, políticas de red | Jerarquía de roles con grants |
| 07 | mar 12/01 | 2.2 | Seguridad por fila y columna, tagging, políticas de privacidad, Trust Center, cifrado de claves, alertas, notificaciones, linaje, replicación | Masking policy y row access policy |
| 08 | mié 13/01 | 2.3 | Resource monitors, cálculo de créditos, `ACCOUNT_USAGE`, presupuestos, centros de costos. **Quiz D2** | Crear un resource monitor |
| 09 | jue 14/01 | 3.1 | Formatos, stages internos y externos, directory tables, `COPY INTO` para carga y descarga, manejo de errores | Cargar CSV y JSON con errores a propósito |
| 10 | vie 15/01 | 3.2 | Snowpipe, Snowpipe Streaming, streams, tasks, tablas dinámicas | Stream + task, y lo mismo con una tabla dinámica |

## Semana 3 · Conectividad (D3), rendimiento (D4, 21%) y colaboración (D5, 10%)

| Día | Fecha | Objetivo de la guía | Temas | Lab |
| --- | --- | --- | --- | --- |
| 11 | lun 18/01 | 3.3 | Drivers, conectores, integraciones de storage, API y Git. **Quiz D3 y repaso de semanas 1 y 2** | Sin lab |
| 12 | mar 19/01 | 4.1 | Query Profile: spilling, pruning, joins explosivos, colas. Query history y atribución. Cargas de trabajo | Leer el perfil de una consulta mala |
| 13 | mié 20/01 | 4.2, 4.3 | Query Acceleration, Search Optimization, clustering keys, vistas materializadas. Las 3 cachés | Ver cuándo se usa cada caché |
| 14 | jue 21/01 | 4.4 | Datos semiestructurados y no estructurados, agregación, funciones de ventana. **Quiz D4** | `VARIANT` + `FLATTEN` |
| 15 | vie 22/01 | 5.1 | Time Travel, Fail-safe, cloning, replicación y failover | Recuperar una tabla borrada y clonar |

## Semana 4 · Cierre y simulacros

| Día | Fecha | Objetivo de la guía | Actividad |
| --- | --- | --- | --- |
| 16 | lun 25/01 | 5.2, 5.3 | Secure Data Sharing, reader accounts, clean rooms, Marketplace, listings, Native Apps. **Quiz D5** |
| 17 | mar 26/01 | Todos | **Simulacro 1**: completo, no visto, con tiempo |
| 18 | mié 27/01 | Los flojos | Repaso error por error |
| 19 | jue 28/01 | Todos | **Simulacro 2**: completo, no visto, con tiempo |
| 20 | vie 29/01 | Los flojos | Repaso y decisión go/no-go |

## Go/no-go

Se reserva el examen si se cumplen las tres:

- Los 16 días de contenido vistos.
- ≥ 80% en el primer intento de un simulacro no visto.
- Ningún dominio por debajo de 70% en ese simulacro.

Si falta alguna, se usa la semana del 01/02 para reforzar y se toma un tercer simulacro no visto.

## Rutina diaria

| Bloque | Día de 1 h | Día de 2 h | Día de 3 h |
| --- | --- | --- | --- |
| Repaso activo | 10 min | 15 min | 20 min |
| Tema | 35 min | 55 min | 75 min |
| Lab | — | 30 min | 50 min |
| Quiz y errores | 15 min | 20 min | 35 min |

Si se atrasa un día, se corre el plan. No se fusionan días ni se saltean temas.
