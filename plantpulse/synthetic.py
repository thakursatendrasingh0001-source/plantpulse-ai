import numpy as np
import pandas as pd

COLUMNS = ["temperature_c", "vibration_mm_s", "current_a", "pressure_bar"]


def generate_baseline(rows: int = 2500, seed: int = 42) -> pd.DataFrame:
    """Generate reproducible, plausible demo telemetry; not real plant data."""
    rng = np.random.default_rng(seed)
    temp = rng.normal(64, 4.5, rows)
    vibration = rng.normal(2.8, 0.65, rows).clip(0.2)
    current = rng.normal(10.5, 1.2, rows).clip(1)
    pressure = rng.normal(5.2, 0.45, rows).clip(0.5)
    return pd.DataFrame(dict(zip(COLUMNS, [temp, vibration, current, pressure])))


def generate_scenario(kind: str = "normal", seed: int | None = None) -> dict[str, float]:
    rng = np.random.default_rng(seed)
    sample = {
        "temperature_c": float(rng.normal(64, 4)),
        "vibration_mm_s": float(max(0.2, rng.normal(2.8, 0.5))),
        "current_a": float(max(1, rng.normal(10.5, 1))),
        "pressure_bar": float(max(0.5, rng.normal(5.2, 0.4))),
    }
    if kind == "bearing_wear":
        sample.update(temperature_c=91.0, vibration_mm_s=11.8, current_a=13.2)
    elif kind == "overheating":
        sample.update(temperature_c=108.0, current_a=15.4)
    elif kind == "pressure_loss":
        sample.update(pressure_bar=1.1, current_a=13.0)
    elif kind != "normal":
        raise ValueError("Scenario must be normal, bearing_wear, overheating, or pressure_loss")
    return sample
