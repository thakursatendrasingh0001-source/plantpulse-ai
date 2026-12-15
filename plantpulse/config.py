import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = Path(os.getenv("PLANTPULSE_MODEL_PATH", ROOT / "models" / "isolation_forest.joblib"))
DB_PATH = Path(os.getenv("PLANTPULSE_DB_PATH", ROOT / "data" / "plantpulse.db"))
RANDOM_STATE = 42
