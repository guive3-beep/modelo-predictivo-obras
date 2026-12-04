"""Entrena y compara modelos para alerta temprana de retrasos.

Uso:
  python src/train.py --data data/plantilla_registros.csv

La partición se realiza por proyecto para evitar que un mismo proyecto
aparezca en entrenamiento y prueba. El script no crea datos sintéticos.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, confusion_matrix,
)
from sklearn.model_selection import GroupShuffleSplit
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression


ID_COLS = ["proyecto_id", "periodo_fecha"]
DEFAULT_TARGET = "retraso_futuro"


def make_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    numeric = X.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical = [c for c in X.columns if c not in numeric]
    transformers = []
    if numeric:
        num_pipe = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ])
        transformers.append(("num", num_pipe, numeric))
    if categorical:
        cat_pipe = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ])
        transformers.append(("cat", cat_pipe, categorical))
    if not transformers:
        raise ValueError("No hay variables predictoras utilizables.")
    return ColumnTransformer(transformers, remainder="drop")


def metrics_for(model, X_test, y_test):
    pred = model.predict(X_test)
    result = {
        "accuracy": float(accuracy_score(y_test, pred)),
        "precision": float(precision_score(y_test, pred, zero_division=0)),
        "recall": float(recall_score(y_test, pred, zero_division=0)),
        "f1": float(f1_score(y_test, pred, zero_division=0)),
        "confusion_matrix_labels_0_1": confusion_matrix(
            y_test, pred, labels=[0, 1]
        ).tolist(),
    }
    if hasattr(model, "predict_proba") and len(np.unique(y_test)) == 2:
        prob = model.predict_proba(X_test)[:, 1]
        result["roc_auc"] = float(roc_auc_score(y_test, prob))
        result["pr_auc_average_precision"] = float(
            average_precision_score(y_test, prob)
        )
    else:
        result["roc_auc"] = None
        result["pr_auc_average_precision"] = None
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/plantilla_registros.csv")
    parser.add_argument("--target", default=DEFAULT_TARGET)
    parser.add_argument("--test-size", type=float, default=0.25)
    parser.add_argument("--random-state", type=int, default=42)
    args = parser.parse_args()

    path = Path(args.data)
    if not path.exists():
        raise SystemExit(f"No se encontró el archivo: {path}")
    df = pd.read_csv(path)
    required = {"proyecto_id", args.target}
    missing = required - set(df.columns)
    if missing:
        raise SystemExit(f"Faltan columnas obligatorias: {sorted(missing)}")
    df = df.dropna(subset=["proyecto_id", args.target]).copy()
    if df.empty:
        raise SystemExit("No hay registros etiquetados. No se entrenó ningún modelo.")
    df[args.target] = pd.to_numeric(df[args.target], errors="coerce")
    df = df.dropna(subset=[args.target])
    if not set(df[args.target].unique()).issubset({0, 1}):
        raise SystemExit("La etiqueta debe contener únicamente 0 y 1.")
    if df["proyecto_id"].nunique() < 4:
        raise SystemExit("Se requieren al menos 4 proyectos para esta partición inicial; esto no constituye una justificación de suficiencia muestral.")

    excluded = [c for c in [args.target, "proyecto_id", "periodo_fecha"] if c in df]
    X = df.drop(columns=excluded)
    y = df[args.target].astype(int)
    groups = df["proyecto_id"].astype(str)

    splitter = GroupShuffleSplit(
        n_splits=30, test_size=args.test_size, random_state=args.random_state
    )
    split = None
    for train_idx, test_idx in splitter.split(X, y, groups):
        if y.iloc[train_idx].nunique() == 2 and y.iloc[test_idx].nunique() == 2:
            split = (train_idx, test_idx)
            break
    if split is None:
        raise SystemExit("No se logró una partición por proyecto con ambas clases en train y test. Se requiere más información/proyectos o revisar el diseño de validación.")
    train_idx, test_idx = split
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

    models = {
        "logistic": LogisticRegression(max_iter=2000, class_weight="balanced"),
        "random_forest": RandomForestClassifier(
            n_estimators=400, min_samples_leaf=2, class_weight="balanced",
            random_state=args.random_state
        ),
        "mlp": MLPClassifier(
            hidden_layer_sizes=(16, 8), activation="relu", solver="adam",
            alpha=0.001, early_stopping=True, max_iter=1500,
            random_state=args.random_state
        ),
    }

    output = Path("outputs")
    output.mkdir(exist_ok=True)
    report = {
        "data_file": str(path),
        "n_rows": int(len(df)),
        "n_projects": int(groups.nunique()),
        "train_projects": int(groups.iloc[train_idx].nunique()),
        "test_projects": int(groups.iloc[test_idx].nunique()),
        "positive_rate": float(y.mean()),
        "metrics": {},
        "warning": "Evaluación exploratoria de una partición agrupada; no sustituye validación externa ni temporal."
    }

    for name, estimator in models.items():
        pipeline = Pipeline([
            ("preprocess", make_preprocessor(X)),
            ("model", estimator),
        ])
        pipeline.fit(X_train, y_train)
        report["metrics"][name] = metrics_for(pipeline, X_test, y_test)
        joblib.dump(pipeline, output / f"modelo_{name}.joblib")

    (output / "metricas.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
