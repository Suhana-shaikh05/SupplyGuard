
from app.services.attack_simulator.attack_manager import (
    run_all_simulations
)

from app.services.attack_simulator.typosquatting_attack import (
    simulate_typosquatting_attack
)

from app.services.attack_simulator.dependency_confusion import (
    simulate_dependency_confusion
)

from app.services.attack_simulator.compromised_update import (
    simulate_compromised_update
)


def test_run_all_simulations():
    report = run_all_simulations()

    assert report["total_simulations"] == 3
    assert len(report["results"]) == 3


def test_typosquatting_attack_detection():
    result = simulate_typosquatting_attack(
        trusted_package="requests",
        fake_package="reqeusts"
    )

    assert result["attack_type"] == "Typosquatting Attack"
    assert result["attack_detected"] is True
    assert result["detection_status"] == "Attack Detected"
    assert result["recommendation"]


def test_dependency_confusion_detection():
    result = simulate_dependency_confusion(
        package_name="company-utils",
        internal_version=1.0,
        public_version=2.0,
        expected_source="private",
        actual_source="public"
    )

    assert result["attack_type"] == "Dependency Confusion Attack"
    assert result["attack_detected"] is True
    assert result["status"] == "Attack Detected"
    assert result["recommendation"]


def test_compromised_update_detection():
    result = simulate_compromised_update(
        package_name="sample-library",
        old_version="1.0",
        new_version="2.0",
        original_content="Normal package code",
        updated_content="Suspicious modified package code"
    )

    assert result["attack_type"] == "Compromised Package Update"
    assert result["content_changed"] is True
    assert result["status"] == "Suspicious Update Detected"
    assert result["original_hash"] != result["updated_hash"]


def test_unchanged_package_update():
    result = simulate_compromised_update(
        package_name="sample-library",
        old_version="1.0",
        new_version="1.1",
        original_content="Normal package code",
        updated_content="Normal package code"
    )

    assert result["content_changed"] is False
    assert result["status"] == "No Content Change Detected"
