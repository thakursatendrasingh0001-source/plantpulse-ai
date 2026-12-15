import pandas as pd
import pytest

from plantpulse.features import build_features


def test_feature_engineering_adds_interaction():
    frame = pd.DataFrame(
        [
            {
                "temperature_c": 60,
                "vibration_mm_s": 2,
                "current_a": 10,
                "pressure_bar": 5,
            }
        ]
    )
    result = build_features(frame)
    assert result.iloc[0]["temp_vibration_interaction"] == 120


def test_missing_feature_is_rejected():
    with pytest.raises(ValueError):
        build_features(pd.DataFrame([{"temperature_c": 60}]))
