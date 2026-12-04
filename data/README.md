# Datos y diccionario

## Unidad de observación

Una fila representa un proyecto de obra pública observado en un periodo (por ejemplo, un mes). La periodicidad final debe ser consistente para todos los proyectos y sustentarse en la disponibilidad de expedientes, valorizaciones e informes.

## Campos de la plantilla

| Campo | Descripción | Tipo / unidad |
|---|---|---|
| proyecto_id | Código anonimizado y estable de la obra | texto |
| periodo_fecha | Fecha de corte de la observación | fecha ISO YYYY-MM-DD |
| avance_programado_pct | Avance físico acumulado programado a la fecha de corte | porcentaje 0–100 |
| avance_ejecutado_pct | Avance físico acumulado ejecutado a la fecha de corte | porcentaje 0–100 |
| desviacion_cronograma_dias | Desviación acumulada del cronograma, según regla documentada | días |
| disponibilidad_recursos_pct | Disponibilidad de recursos según instrumento definido | porcentaje 0–100 |
| rendimiento_recursos | Indicador de rendimiento, con unidad y método documentados | numérico |
| valorizacion_programada_soles | Monto programado acumulado o del periodo; elegir uno y mantenerlo | S/ |
| valorizacion_ejecutada_soles | Monto ejecutado/valorizado con la misma base temporal | S/ |
| desviacion_financiera_pct | Desviación calculada según fórmula documentada | porcentaje |
| numero_adicionales | Número de prestaciones adicionales aprobadas/acumuladas a la fecha | conteo |
| ampliacion_plazo_dias | Días de ampliación aprobados acumulados a la fecha | días |
| numero_suspensiones | Número de suspensiones registradas hasta la fecha de corte | conteo |
| incidencias_administrativas | Conteo según catálogo operacional definido | conteo |
| retraso_futuro | Etiqueta del evento en el horizonte posterior a la fecha de corte | 0/1 |

## Reglas de calidad

- No usar nombres, RUC, DNI ni datos personales; utilizar códigos de proyecto.
- Conservar una ficha de procedencia, fecha de extracción y documento fuente.
- No mezclar montos acumulados con montos mensuales.
- Definir fórmulas, denominadores y tratamiento de ceros antes del análisis.
- Diferenciar hechos aprobados de solicitudes en trámite.
- No completar valores desconocidos con cero.
- No calcular predictores con documentos emitidos después de la fecha de corte.
- Verificar duplicados por proyecto y periodo.
- La etiqueta futura debe construirse con documentos posteriores al corte y nunca incorporarse como predictor.

La plantilla es un esquema inicial; adaptar los campos a lo que realmente esté contemplado en el plan de tesis y disponible en los expedientes.
