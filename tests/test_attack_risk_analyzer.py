
from app.services.attack_simulator.attack_risk_analyzer import (
    assess_attack_risk
)


def test_typosquatting_risk():
    result = assess_attack_risk({
        "attack_type": "Typosquatting Attack",
        "attack_detected": True
    })

    assert result["risk_score"] == 85
    assert result["risk_level"] == "Critical"
    assert result["defense_action"] == "Block and review"


def test_dependency_confusion_risk():
    result = assess_attack_risk({
        "attack_type": "Dependency Confusion Attack",
        "attack_detected": True
    })

    assert result["risk_score"] == 90
    assert result["risk_level"] == "Critical"


def test_compromised_update_risk():
    result = assess_attack_risk({
        "attack_type": "Compromised Package Update",
        "content_changed": True
    })

    assert result["risk_score"] == 80
    assert result["risk_level"] == "High"


def test_no_attack_detected():
    result = assess_attack_risk({
        "attack_type": "Typosquatting Attack",
        "attack_detected": False
    })

    assert result["risk_score"] == 0
    assert result["risk_level"] == "Safe"
    assert result["defense_action"] == "Allow"
