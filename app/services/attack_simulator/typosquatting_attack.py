
from app.services.typosquatting_detector import check_typosquatting


def simulate_typosquatting_attack(
    trusted_package,
    fake_package
):

    # Simulate a user selecting a fake package name
    detection_result = check_typosquatting(fake_package)

    detected = (
        detection_result["status"] == "Suspicious package name"
        and detection_result["similar_to"] == trusted_package
    )

    return {
        "attack_type": "Typosquatting Attack",
        "trusted_package": trusted_package,
        "fake_package": fake_package,
        "attack_detected": detected,
        "detection_status": (
            "Attack Detected" if detected
            else "Attack Not Detected"
        ),
        "similarity": detection_result["similarity"],
        "recommendation": (
            "Do not install the suspicious package. "
            "Verify the package name on the official PyPI website."
            if detected
            else "Verify the package source and publisher before installation."
        )
    }
