
from app.services.attack_simulator.compromised_update import (
    simulate_compromised_update
)


def test_modified_package_content_is_detected():
    result = simulate_compromised_update(
        package_name="sample-library",
        old_version="1.0",
        new_version="2.0",
        original_content="Normal package code",
        updated_content="Modified package code"
    )

    assert result["content_changed"] is True
    assert result["status"] == "Suspicious Update Detected"
    assert result["original_hash"] != result["updated_hash"]


def test_identical_content_has_same_hash():
    result = simulate_compromised_update(
        package_name="sample-library",
        old_version="1.0",
        new_version="2.0",
        original_content="Normal package code",
        updated_content="Normal package code"
    )

    assert result["content_changed"] is False
    assert result["original_hash"] == result["updated_hash"]
    assert result["status"] == "No Content Change Detected"


def test_different_content_produces_different_hashes():
    result = simulate_compromised_update(
        package_name="demo-package",
        old_version="1.0",
        new_version="1.1",
        original_content="Original content",
        updated_content="Changed content"
    )

    assert result["original_hash"] != result["updated_hash"]


def test_package_version_details():
    result = simulate_compromised_update(
        package_name="sample-library",
        old_version="1.0",
        new_version="2.0",
        original_content="Code A",
        updated_content="Code B"
    )

    assert result["package"] == "sample-library"
    assert result["old_version"] == "1.0"
    assert result["new_version"] == "2.0"
    assert result["attack_type"] == "Compromised Package Update"
    assert result["recommendation"]
