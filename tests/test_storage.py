from plantpulse.storage import IncidentStore


def test_store_round_trip(tmp_path):
    store = IncidentStore(tmp_path / "events.db")
    record = {
        "machine_id": "PUMP-01",
        "timestamp": "2026-12-15T00:00:00Z",
        "anomaly": True,
        "anomaly_score": 0.2,
        "health_score": 50,
        "severity": "WARNING",
        "explanations": ["test"],
    }
    store.add(record)
    assert store.recent()[0]["machine_id"] == "PUMP-01"
    assert store.summary() == {"total_readings": 1, "anomalies": 1}
