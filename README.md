# Modelo predictivo de retrasos en obras públicas

## Aplicación web

La aplicación está preparada para GitHub Pages y se publicará en:

https://guive3-beep.github.io/modelo-predictivo-obras/

### Activar GitHub Pages

1. Abre Settings del repositorio.
2. Entra a Pages.
3. En Build and deployment, selecciona Deploy from a branch.
4. Elige la rama main y la carpeta /(root).
5. Pulsa Save y espera la publicación.

La página carga CSV, separa proyectos completos entre entrenamiento y prueba, entrena una red neuronal MLP en el navegador y muestra métricas y predicciones. TensorFlow.js se carga desde un CDN; se necesita internet. Los datos se procesan localmente y el modelo queda en memoria durante la sesión.

## Uso

Descarga la plantilla, completa los registros históricos reales, carga el CSV y ejecuta el entrenamiento. Se requieren las columnas proyecto_id, periodo_fecha y retraso_futuro. Los predictores deben ser numéricos. retraso_futuro debe estar codificada como 0 o 1.

## Modelo y límites

La aplicación web implementa una MLP con capas ocultas de 16 y 8 neuronas, ReLU y salida sigmoide. Los valores faltantes se imputan con medianas del conjunto de entrenamiento y los predictores se estandarizan. La prueba se separa por proyecto; la validación interna durante el entrenamiento divide filas del conjunto de entrenamiento, por lo que las métricas deben interpretarse como exploratorias.

No se incluyen datos reales ni resultados precalculados. El horizonte de anticipación y la definición documental de retraso futuro deben establecerse en el protocolo de tesis; no se presupone un horizonte de 30 días. La versión web entrena la MLP; regresión logística y Random Forest están disponibles en el flujo Python local. El modelo no se guarda de forma persistente.

## Flujo Python

Consulta requirements.txt, src/train.py, src/predict.py y docs/protocolo_validacion.md para el flujo local reproducible.
