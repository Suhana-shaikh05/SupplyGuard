
from app.services.attack_simulator.typosquatting_attack import (
    simulate_typosquatting_attack
)


def test_typosquatting_attack_detected():
    result = simulate_typosquatting_attack(
        trusted_package="requests",
        fake_package="reqeusts"
    )

    assert result["attack_type"] == "Typosquatting Attack"
    assert result["trusted_package"] == "requests"
    assert result["fake_package"] == "reqeusts"
    assert result["attack_detected"] is True
    assert result["detection_status"] == "Attack Detected"
    assert result["similarity"] >= 0.80
    assert result["recommendation"]


def test_typosquatting_attack_not_detected():
    result = simulate_typosquatting_attack(
        trusted_package="requests",
        fake_package="unknownpackage"
    )

    assert result["attack_detected"] is False
    assert result["detection_status"] == "Attack Not Detected"
    assert result["recommendation"]


def test_trusted_package_is_not_flagged_as_attack():
    result = simulate_typosquatting_attack(
        trusted_package="requests",
        fake_package="requests"
    )

    assert result["attack_detected"] is False
    assert result["detection_status"] == "Attack Not Detected"
