from dataclasses import dataclass

@dataclass(frozen=True)
class SafetyDecision:
    warning_detected: bool
    outcome: str
    message: str

def inspect_for_warning_signs(responses: dict[str, str]) -> SafetyDecision:
    # Deliberately unconfigured: do not invent emergency criteria.
    return SafetyDecision(
        warning_detected=False,
        outcome="rules_not_configured",
        message=(
            "This prototype's warning-sign criteria have not yet been clinically reviewed "
            "and configured. It cannot assess whether symptoms are urgent. If you feel "
            "seriously unwell, symptoms are worsening, or you are concerned, seek prompt "
            "assessment from a qualified healthcare professional or appropriate emergency service."
        ),
    )
