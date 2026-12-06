
def simulate_dependency_confusion(
    package_name,
    internal_version,
    public_version,
    expected_source,
    actual_source
):

    attack_detected = (
        expected_source.lower() != actual_source.lower()
        or (
            expected_source.lower() == "private"
            and public_version > internal_version
        )
    )

    if attack_detected:
        status = "Attack Detected"
        recommendation = (
            "Verify the package source. Use trusted private "
            "repositories and configure dependency source restrictions."
        )
    else:
        status = "No Attack Detected"
        recommendation = (
            "No dependency confusion indicators found in this simulation."
        )

    return {
        "attack_type": "Dependency Confusion Attack",
        "package": package_name,
        "internal_version": internal_version,
        "public_version": public_version,
        "expected_source": expected_source,
        "actual_source": actual_source,
        "attack_detected": attack_detected,
        "status": status,
        "recommendation": recommendation
    }
