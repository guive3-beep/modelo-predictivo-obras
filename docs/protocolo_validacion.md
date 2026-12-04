# Protocolo metodológico de validación

## 1. Definición previa del resultado

Antes de analizar datos, el investigador debe fijar por escrito:
- qué condición documental/técnica constituye retraso;
- cuál es la fecha de corte de cada observación;
- qué horizonte futuro se pronosticará;
- qué tolerancia se admitirá, si corresponde;
- qué documentos se usarán para determinar el resultado.

No existe una definición universal que pueda imponerse sin revisar el plan de tesis y el contexto de las obras. No asumir automáticamente 30 días.

## 2. Prevención de fuga de información

Todos los predictores de una fila deben ser conocidos en la fecha de corte. Los datos posteriores solo pueden intervenir en la construcción de la etiqueta. Mantener todas las filas de un mismo proyecto en un solo subconjunto de evaluación.

## 3. División de datos

Separar por `proyecto_id`, no por filas al azar. El conjunto de prueba debe contener proyectos no vistos durante el entrenamiento. Con pocos proyectos, la estimación será inestable; considerar validación cruzada agrupada si el número de grupos lo permite.

El script usa una partición agrupada inicial. Esta partición no es una garantía de representatividad y puede fallar si la clase positiva o negativa es escasa.

## 4. Modelos comparativos

- Regresión logística: línea base.
- Random Forest: comparación no lineal.
- MLP: modelo neuronal propuesto.

La selección final no debe basarse solo en exactitud. Para alertas de retraso, examinar especialmente sensibilidad/recall, precisión, F1, ROC-AUC y, si existe desbalance, PR-AUC. Presentar matriz de confusión y prevalencia de la clase positiva.

## 5. Ajuste y evaluación

El preprocesamiento se ajusta únicamente con los datos de entrenamiento dentro de un pipeline. La selección de hiperparámetros debe realizarse dentro del conjunto de entrenamiento mediante validación agrupada; el conjunto de prueba se reserva para la evaluación final.

Con una muestra reducida, evitar búsquedas extensas de hiperparámetros y reportar la incertidumbre. No afirmar superioridad estadística con diferencias pequeñas o una sola partición.

## 6. Interpretación y límites

Una asociación predictiva no demuestra causalidad. Las probabilidades requieren evaluación de calibración antes de interpretarse como riesgo real. Documentar cambios de normativa, entidad, modalidad de ejecución y periodo que puedan afectar la generalización.

## 7. Criterios de suficiencia

No se fija aquí un tamaño muestral mínimo universal. Debe justificarse a partir del número de proyectos independientes, número de eventos de retraso, número de predictores, granularidad temporal y complejidad de los modelos. Si la base no soporta una RNA, la tesis debe reconocerlo y considerar un modelo más parsimonioso en lugar de forzar el entrenamiento.
