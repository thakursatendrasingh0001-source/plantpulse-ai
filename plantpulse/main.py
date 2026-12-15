from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query

from .analysis import AnomalyAnalyzer
from .config import DB_PATH, MODEL_PATH
from .model import load_or_train
from .schemas import TelemetryIn
from .storage import IncidentStore


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.analyzer = AnomalyAnalyzer(load_or_train(MODEL_PATH))
    app.state.store = IncidentStore(DB_PATH)
    yield


app = FastAPI(
    title="PlantPulse AI",
    version="1.0.0",
    description="Explainable industrial anomaly detection demo API.",
    lifespan=lifespan,
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "PlantPulse AI"}


@app.post("/api/v1/analyze")
def analyze(payload: TelemetryIn):
    reading = payload.model_dump(exclude={"machine_id", "timestamp"})
    result = app.state.analyzer.analyze(payload.machine_id, reading)
    result["timestamp"] = payload.timestamp.isoformat()
    app.state.store.add(result)
    return result


@app.get("/api/v1/incidents")
def incidents(machine_id: str | None = None, limit: int = Query(50, ge=1, le=500)):
    return app.state.store.recent(limit=limit, machine_id=machine_id)


@app.get("/api/v1/summary")
def summary():
    return app.state.store.summary()


@app.get("/api/v1/machines/{machine_id}/latest")
def latest(machine_id: str):
    records = app.state.store.recent(limit=1, machine_id=machine_id)
    if not records:
        raise HTTPException(status_code=404, detail="No telemetry found for this machine")
    return records[0]
