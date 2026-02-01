def make_result(
    name: str,
    severity: str,
    evidence: str,
    confidence: float = 1.0
) -> dict:
    return {
        "name": name,
        "severity": severity,
        "confidence": confidence,
        "evidence": evidence,
    }
