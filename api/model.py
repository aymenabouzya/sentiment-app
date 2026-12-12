import logging
import os
from pathlib import Path

import joblib

logger = logging.getLogger("uvicorn.error")
MODEL_PATH = Path(os.getenv("MODEL_PATH", "models/sentiment.joblib"))
SEUIL_ABSTENTION = 0.60


def load_model(path: Path | None = None):
    global model
    chemin = Path(path) if path else MODEL_PATH
    if not chemin.exists():
        raise FileNotFoundError(f"{chemin} non trouve")
    model = joblib.load(chemin)
    logger.info("Modele charge depuis %s", chemin)
    return model


model = load_model()

def predict(text: str) -> dict:
    """Prédiction avec abstention si confiance < seuil"""
    proba = model.predict_proba([text])[0]
    score = max(proba)

    if score < SEUIL_ABSTENTION:
        return {"label": "INDETERMINE", "score": float(score)}

    label = model.classes_[proba.argmax()].upper()  # ← Ajoute .upper()
    return {"label": label, "score": float(score)}