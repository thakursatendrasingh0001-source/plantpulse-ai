import argparse
from pathlib import Path

from .config import MODEL_PATH
from .model import save_model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train the PlantPulse demo anomaly detector")
    parser.add_argument("--output", default=str(MODEL_PATH))
    args = parser.parse_args()
    path = save_model(Path(args.output))
    print(f"Saved IsolationForest model to {path}")
