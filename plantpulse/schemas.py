from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict, Field


class TelemetryIn(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "machine_id": "PUMP-01",
                "temperature_c": 78.2,
                "vibration_mm_s": 8.4,
                "current_a": 12.1,
                "pressure_bar": 4.8,
            }
        }
    )
    machine_id: str = Field(min_length=2, max_length=40)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    temperature_c: float = Field(ge=-20, le=250)
    vibration_mm_s: float = Field(ge=0, le=100)
    current_a: float = Field(ge=0, le=1000)
    pressure_bar: float = Field(ge=0, le=500)


class AnalysisOut(BaseModel):
    machine_id: str
    anomaly: bool
    anomaly_score: float
    health_score: int
    severity: str
    explanations: list[str]
    recommendations: list[str]
    timestamp: datetime
