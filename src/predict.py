"""Genera una predicción con un pipeline previamente entrenado."""
from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import pandas as pd


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="Ruta al archivo .joblib")
    parser.add_argument("--input", required=True, help="CSV con un registro o más")
    args = parser.parse_args()

    model_path, input_path = Path(args.model), Path(args.input)
    if not model_path.exists():
        raise SystemExit(f"No se encontró el modelo: {model_path}")
    if not input_path.exists():
        raise SystemExit(f"No se encontró el CSV: {input_path}")

    data = pd.read_csv(input_path)
    data = data.drop(columns=[
        c for c in ["proyecto_id", "periodo_fecha", "retraso_futuro"]
        if c in data.columns
    ])
    model = joblib.load(model_path)
    if not hasattr(model, "predict_proba"):
        raise SystemExit("El modelo no proporciona probabilidades.")
    probabilities = model.predict_proba(data)[:, 1]
    threshold = 0.5
    result = pd.DataFrame({
        "probabilidad_retraso": probabilities,
        "clasificacion_umbral_0_5": (probabilities >= threshold).astype(int),
    })
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
