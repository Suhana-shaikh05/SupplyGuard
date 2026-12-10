
from app.services.attack_simulator.dependency_confusion import (
    simulate_dependency_confusion
)


def test_dependency_confusion_detected_wrong_source():
    result = simulate_dependency_confusion(
        package_name="company-utils",
        internal_version=1.0,
        public_version=2.0,
        expected_source="private",
        actual_source="public"
    )

    assert result["attack_detected"] is True
    assert result["status"] == "Attack Detected"
    assert result["package"] == "company-utils"


def test_dependency_confusion_detected_higher_public_version():
    result = simulate_dependency_confusion(
        package_name="company-utils",
        internal_version=1.0,
        public_version=2.0,
        expected_source="private",
        actual_source="private"
    )

    assert result["attack_detected"] is True
    assert result["status"] == "Attack Detected"


def test_no_dependency_confusion_detected():
    result = simulate_dependency_confusion(
        package_name="company-utils",
        internal_version=2.0,
        public_version=1.0,
        expected_source="private",
        actual_source="private"
    )

    assert result["attack_detected"] is False
    assert result["status"] == "No Attack Detected"


def test_source_comparison_is_case_insensitive():
    result = simulate_dependency_confusion(
        package_name="company-utils",
        internal_version=2.0,
        public_version=1.0,
        expected_source="PRIVATE",
        actual_source="private"
    )

    assert result["attack_detected"] is False
    assert result["status"] == "No Attack Detected"
