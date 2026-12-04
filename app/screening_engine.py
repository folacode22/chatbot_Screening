from app.guardrails import inspect_for_warning_signs

def evaluate_screening(responses: dict[str, str]) -> dict:
    # No arbitrary symptom weights, clinical thresholds, diagnosis, or treatment advice.
    safety = inspect_for_warning_signs(responses)
    return {
        "outcome": safety.outcome,
        "warning_detected": safety.warning_detected,
        "message": safety.message,
        "clinical_validation_status": "not_validated",
    }
