# PlantPulse AI — Explainable Predictive Maintenance

**A Python machine-learning project for industrial sensor anomaly detection, machine-health scoring and explainable maintenance insights.**

PlantPulse combines an Isolation Forest model with transparent sensor-band explanations. It ingests temperature, vibration, motor current and pressure readings, flags unusual patterns, stores results in SQLite, and exposes a REST API. A deterministic simulator makes the project reproducible without physical hardware.

> **Honest scope:** this is a portfolio-grade proof of concept trained on synthetic data. It is not validated on real plant data, does not predict a certified failure date or remaining useful life, and its demo operating bands must be calibrated for each machine before operational use.

## What makes it technically interesting

- Unsupervised anomaly detection with scikit-learn Isolation Forest.
- Feature engineering, including a temperature-vibration interaction feature.
- Human-readable explanations and maintenance recommendations alongside model output.
- Transparent health score and severity mapping (not an RUL prediction).
- FastAPI service with typed request validation and interactive OpenAPI docs.
- SQLite persistence, machine-specific incident history and summary metrics.
- Reproducible synthetic telemetry scenarios: normal, bearing wear, overheating and pressure loss.
- Unit tests, linting, Docker and GitHub Actions CI.

## Architecture

```text
Synthetic simulator / real sensor gateway
                 |
                 v
          FastAPI ingestion
                 |
                 v
       Feature engineering layer
                 |
                 v
       Isolation Forest model
                 |
        +--------+---------+
        |                  |
        v                  v
  Sensor-band          Anomaly score
  explanations              |
        +--------+---------+
                 |
                 v
     Health score + severity
                 |
                 v
       SQLite incident store
                 |
                 v
     REST API / OpenAPI docs
```

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m plantpulse.train
uvicorn plantpulse.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for interactive API documentation.

## Send a sample

```bash
curl -X POST http://127.0.0.1:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{"machine_id":"PUMP-01","temperature_c":91,"vibration_mm_s":11.8,"current_a":13.2,"pressure_bar":5.1}'
```

Other endpoints:

- `GET /health` — service health
- `GET /api/v1/incidents?machine_id=PUMP-01&limit=20` — recent analysis history
- `GET /api/v1/summary` — total readings and anomaly count
- `GET /api/v1/machines/PUMP-01/latest` — latest machine reading

## Run the simulator

With the API running in another terminal:

```bash
python -m plantpulse.simulate --scenario bearing_wear --machine PUMP-01 --count 5
python -m plantpulse.simulate --scenario overheating --machine MOTOR-02
python -m plantpulse.simulate --scenario normal --machine PUMP-01
```

## Tests and quality checks

```bash
pytest -q
ruff check .
```

## Docker

```bash
docker build -t plantpulse-ai .
docker run --rm -p 8000:8000 plantpulse-ai
```

## Suggested next-level extensions

1. Replace synthetic baseline with timestamped plant telemetry and per-machine calibration.
2. Add rolling-window features, time-series forecasting and alert deduplication.
3. Add model evaluation reports (precision, recall, false-positive rate) using labelled maintenance events.
4. Add drift monitoring and model-version registry before retraining.
5. Add MQTT ingestion and a live dashboard for industrial edge deployments.
6. Add authentication, audit logs and role-based access for production-like operation.

## Interview discussion points

Be ready to explain why Isolation Forest is suitable for an unlabeled anomaly-detection baseline, how feature engineering affects separation, why model scores are not probabilities, how explanations are generated independently of the model, how you would measure false positives on labelled plant data, and why synthetic-data success is not evidence of production accuracy.

## License

MIT. See [LICENSE](LICENSE).
