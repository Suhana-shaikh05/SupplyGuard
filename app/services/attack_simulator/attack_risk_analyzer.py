
def assess_attack_risk(attack_result):
    """
    Calculate risk for a simulated supply chain attack.
    """

    attack_type = attack_result.get("attack_type", "Unknown Attack")

    attack_detected = attack_result.get(
        "attack_detected",
        attack_result.get("content_changed", False)
    )

    if not attack_detected:
        return {
            "attack_type": attack_type,
            "risk_score": 0,
            "risk_level": "Safe",
            "reasons": ["No attack indicators detected"],
            "defense_action": "Allow"
        }

    if attack_type == "Typosquatting Attack":
        risk_score = 85
        reasons = [
            "Package name resembles a trusted package",
            "Potential fake package selection detected"
        ]

    elif attack_type == "Dependency Confusion Attack":
        risk_score = 90
        reasons = [
            "Package source does not match the expected source",
            "Potential untrusted public package substitution"
        ]

    elif attack_type == "Compromised Package Update":
        risk_score = 80
        reasons = [
            "Package content hash changed",
            "Updated package requires integrity verification"
        ]

    else:
        risk_score = 50
        reasons = ["Unknown attack type requires manual review"]

    if risk_score >= 85:
        risk_level = "Critical"
    elif risk_score >= 70:
        risk_level = "High"
    elif risk_score >= 40:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "attack_type": attack_type,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons,
        "defense_action": "Block and review"
    }
