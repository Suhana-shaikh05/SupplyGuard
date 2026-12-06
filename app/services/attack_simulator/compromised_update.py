
import hashlib


def simulate_compromised_update(
    package_name,
    old_version,
    new_version,
    original_content,
    updated_content
):

    original_hash = hashlib.sha256(
        original_content.encode("utf-8")
    ).hexdigest()

    updated_hash = hashlib.sha256(
        updated_content.encode("utf-8")
    ).hexdigest()

    update_detected = original_hash != updated_hash

    return {
        "attack_type": "Compromised Package Update",
        "package": package_name,
        "old_version": old_version,
        "new_version": new_version,
        "original_hash": original_hash,
        "updated_hash": updated_hash,
        "content_changed": update_detected,
        "status": (
            "Suspicious Update Detected"
            if update_detected
            else "No Content Change Detected"
        ),
        "recommendation": (
            "Review the package update before accepting it. "
            "Verify the release through a trusted source."
            if update_detected
            else "No content changes detected in this simulation."
        )
    }
