import json
import sqlite3
from pathlib import Path
from typing import Any


class IncidentStore:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS incidents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    machine_id TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    anomaly INTEGER NOT NULL,
                    anomaly_score REAL NOT NULL,
                    health_score INTEGER NOT NULL,
                    severity TEXT NOT NULL,
                    payload TEXT NOT NULL
                )"""
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_incidents_machine_time "
                "ON incidents(machine_id, timestamp DESC)"
            )

    def _connect(self):
        conn = sqlite3.connect(self.path, timeout=10)
        conn.row_factory = sqlite3.Row
        return conn

    def add(self, result: dict[str, Any]) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO incidents(machine_id,timestamp,anomaly,anomaly_score,health_score,severity,payload) "
                "VALUES(?,?,?,?,?,?,?)",
                (
                    result["machine_id"],
                    result["timestamp"],
                    int(result["anomaly"]),
                    result["anomaly_score"],
                    result["health_score"],
                    result["severity"],
                    json.dumps(result),
                ),
            )

    def recent(self, limit: int = 50, machine_id: str | None = None) -> list[dict[str, Any]]:
        with self._connect() as conn:
            if machine_id:
                rows = conn.execute(
                    "SELECT payload FROM incidents WHERE machine_id=? ORDER BY id DESC LIMIT ?",
                    (machine_id, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT payload FROM incidents ORDER BY id DESC LIMIT ?",
                    (limit,),
                ).fetchall()
        return [json.loads(row["payload"]) for row in rows]

    def summary(self) -> dict[str, int]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT COUNT(*) total, SUM(anomaly) anomalies FROM incidents"
            ).fetchone()
        return {"total_readings": row["total"] or 0, "anomalies": row["anomalies"] or 0}
