
from app.services.attack_simulator.attack_defense import (
    apply_defense
)


def test_critical_risk_is_blocked():
    result = apply_defense({
        "risk_level": "Critical"
    })

    assert result["defense_action"] == "Block"
    assert result["defense_status"] == "Blocked"


def test_high_risk_is_quarantined():
    result = apply_defense({
        "risk_level": "High"
    })

    assert result["defense_action"] == "Quarantine"
    assert result["defense_status"] == "Quarantined"


def test_medium_risk_requires_manual_review():
    result = apply_defense({
        "risk_level": "Medium"
    })

    assert result["defense_action"] == "Manual Review"
    assert result["defense_status"] == "Pending Approval"


def test_safe_package_is_allowed():
    result = apply_defense({
        "risk_level": "Safe"
    })

    assert result["defense_action"] == "Allow"
    assert result["defense_status"] == "Allowed"


def test_unknown_risk_requires_manual_review():
    result = apply_defense({
        "risk_level": "Unknown"
    })

    assert result["defense_action"] == "Manual Review"
    assert result["defense_status"] == "Pending Approval"
