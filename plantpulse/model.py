import joblib
from pathlib import Path

from sklearn.ensemble import IsolationForest

from .features import build_features
from .synthetic import generate_baseline


def train_model(rows: int = 2500, seed: int = 42) -> IsolationForest:
    baseline = generate_baseline(rows, seed)
    model = IsolationForest(
        n_estimators=250,
        contamination=0.025,
        random_state=seed,
        n_jobs=-1,
    )
    model.fit(build_features(baseline))
    return model


def save_model(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(train_model(), path)
    return path


def load_or_train(path: Path) -> IsolationForest:
    if path.exists():
        return joblib.load(path)
    model = train_model()
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    return model
