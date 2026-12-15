from typing import Any

LIMITS = {
    "temperature_c": (48.0, 80.0, "temperature"),
    "vibration_mm_s": (0.8, 5.0, "vibration"),
    "current_a": (7.0, 14.0, "motor current"),
    "pressure_bar": (3.8, 6.5, "pressure"),
}


def explain_reading(reading: dict[str, Any]) -> tuple[list[str], list[str]]:
    explanations: list[str] = []
    recommendations: list[str] = []
    for key, (low, high, label) in LIMITS.items():
        value = float(reading[key])
        if value < low or value > high:
            direction = "below" if value < low else "above"
            explanations.append(f"{label.title()} is {direction} the demo operating band ({low:g}–{high:g}).")
            action = {
                "temperature_c": "Inspect cooling, lubrication and ambient conditions.",
                "vibration_mm_s": "Inspect bearings, alignment, mounting and rotating components.",
                "current_a": "Check motor loading, supply quality and mechanical drag.",
                "pressure_bar": "Inspect for leakage, blockage and pump operating-point changes.",
            }[key]
            recommendations.append(action)
    if not explanations:
        explanations.append("No individual sensor crossed the configured demo bands.")
        recommendations.append("Continue monitoring and compare against the machine's own baseline.")
    return explanations, list(dict.fromkeys(recommendations))


def health_score(anomaly_score: float, explanation_count: int) -> int:
    """A transparent demo score, not a remaining-useful-life estimate."""
    penalty = min(65, explanation_count * 15) + min(20, max(0.0, anomaly_score) * 20)
    return max(0, min(100, round(100 - penalty)))
