import numpy as np
import pandas as pd

FEATURES = [
    "temperature_c",
    "vibration_mm_s",
    "current_a",
    "pressure_bar",
    "temp_vibration_interaction",
]


def build_features(frame: pd.DataFrame) -> pd.DataFrame:
    """Create deterministic model features from raw sensor measurements."""
    required = ["temperature_c", "vibration_mm_s", "current_a", "pressure_bar"]
    missing = set(required) - set(frame.columns)
    if missing:
        raise ValueError(f"Missing telemetry columns: {sorted(missing)}")
    result = frame[required].astype(float).copy()
    result["temp_vibration_interaction"] = result["temperature_c"] * result["vibration_mm_s"]
    if not np.isfinite(result.to_numpy()).all():
        raise ValueError("Telemetry contains non-finite numeric values")
    return result[FEATURES]
