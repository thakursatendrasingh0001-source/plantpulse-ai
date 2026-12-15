from datetime import datetime, timezone
from typing import Any

import pandas as pd

from .explain import explain_reading, health_score
from .features import build_features


class AnomalyAnalyzer:
    def __init__(self, model):
        self.model = model

    def analyze(self, machine_id: str, reading: dict[str, Any]) -> dict[str, Any]:
        frame = pd.DataFrame([reading])
        features = build_features(frame)
        prediction = int(self.model.predict(features)[0])
        raw_score = float(-self.model.decision_function(features)[0])
        explanations, recommendations = explain_reading(reading)

        # The model is combined with transparent operating-band checks so a
        # clearly out-of-band sensor value cannot be hidden by the model score.
        out_of_band = any(
            float(reading[key]) < low or float(reading[key]) > high
            for key, (low, high, _) in {
                "temperature_c": (48, 80, ""),
                "vibration_mm_s": (0.8, 5, ""),
                "current_a": (7, 14, ""),
                "pressure_bar": (3.8, 6.5, ""),
            }.items()
        )
        anomaly = prediction == -1 or out_of_band
        score = health_score(raw_score, len(explanations) if anomaly else 0)
        severity = "CRITICAL" if score < 45 else "WARNING" if anomaly else "NORMAL"

        return {
            "machine_id": machine_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "anomaly": bool(anomaly),
            "anomaly_score": round(raw_score, 5),
            "health_score": score,
            "severity": severity,
            "explanations": explanations,
            "recommendations": recommendations,
            "measurements": {key: float(value) for key, value in reading.items()},
            "model": "IsolationForest + transparent sensor-band explanations",
        }
