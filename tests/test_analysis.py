from plantpulse.analysis import AnomalyAnalyzer
from plantpulse.model import train_model


def test_bearing_wear_is_flagged():
    analyzer = AnomalyAnalyzer(train_model(rows=700))
    result = analyzer.analyze(
        "PUMP-01",
        {
            "temperature_c": 91,
            "vibration_mm_s": 11.8,
            "current_a": 13.2,
            "pressure_bar": 5.1,
        },
    )
    assert result["anomaly"] is True
    assert result["severity"] in {"WARNING", "CRITICAL"}
    assert result["explanations"]
