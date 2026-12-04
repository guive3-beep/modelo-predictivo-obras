# Modelo predictivo de retrasos en obras públicas

Repositorio de desarrollo académico para la tesis sobre un modelo de alerta temprana de retrasos en proyectos de construcción pública en Ayacucho.

> **Estado:** prototipo metodológico y computacional. No contiene resultados empíricos ni un modelo entrenado con datos reales. La validez de las predicciones dependerá de la calidad, cantidad y representatividad de los registros históricos.

## Objetivo del repositorio

Preparar un flujo reproducible para:
1. organizar registros históricos por proyecto y periodo;
2. definir y construir una variable objetivo de retraso futuro;
3. entrenar modelos de clasificación;
4. comparar una red neuronal multicapa (MLP) con modelos de referencia;
5. evaluar el desempeño evitando fuga de información entre proyectos;
6. generar probabilidades de alerta para nuevos registros.

## Modelos incluidos

- Regresión logística: referencia interpretable.
- Random Forest: referencia no lineal basada en árboles.
- Perceptrón multicapa (MLP): red neuronal artificial con dos capas ocultas configurables.

La configuración inicial de MLP (16 y 8 neuronas) es un punto de partida experimental, no una arquitectura óptima demostrada. Debe ajustarse mediante validación y justificarse en la tesis.

## Estructura

```
data/
  README.md
  plantilla_registros.csv
docs/
  protocolo_validacion.md
src/
  train.py
  predict.py
outputs/
  .gitkeep
requirements.txt
```

## Requisitos

Python 3.10 o superior.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate
pip install -r requirements.txt
```

## Preparar los datos

Completar `data/plantilla_registros.csv` con observaciones reales. Cada fila representa un proyecto en un periodo. `proyecto_id` debe identificar de forma consistente cada obra.

La variable `retraso_futuro` debe codificarse como:
- `1`: el proyecto incurre en retraso dentro del horizonte futuro definido en el protocolo;
- `0`: no incurre en ese evento dentro del horizonte.

**No etiquetar filas usando información que todavía no estaba disponible en la fecha de predicción.** La regla exacta del evento, tolerancia y horizonte debe aprobarse en el plan metodológico antes de construir la base definitiva.

## Entrenar y comparar

```bash
python src/train.py --data data/plantilla_registros.csv --target retraso_futuro
```

El script separa grupos por proyecto para que observaciones de un mismo proyecto no queden repartidas entre entrenamiento y prueba. Si los datos no permiten formar conjuntos con ambas clases, se detiene y solicita revisar la base; no inventa resultados.

Los artefactos se guardan en `outputs/`.

## Predecir

Después de entrenar:

```bash
python src/predict.py --model outputs/modelo_mlp.joblib --input data/nuevo_registro.csv
```

El CSV de entrada debe contener las mismas variables predictoras que la plantilla, excepto las columnas identificadoras, temporales y la etiqueta objetivo.

## Interpretación académica

Este repositorio implementa una base técnica inicial. Antes de usarlo como resultado de tesis se requiere:
- adecuar variables y definiciones al plan de tesis aprobado;
- documentar la fuente y trazabilidad de cada dato;
- justificar tamaño de muestra y periodo de estudio;
- definir el retraso y horizonte con criterio técnico/documental;
- tratar valores faltantes y desbalance de clases;
- validar temporalmente y, de ser posible, en proyectos o entidades no usados para entrenar;
- reportar métricas con intervalos o análisis de incertidumbre cuando el tamaño muestral lo permita;
- no interpretar importancia de variables como causalidad.

Consulta `docs/protocolo_validacion.md`.
