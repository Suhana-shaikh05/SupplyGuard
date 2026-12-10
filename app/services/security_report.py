
def generate_security_report(scanner_report, attack_report):
    """
    Combine dependency scanner and attack simulator results
    into one unified SupplyGuard security report.

    This function only analyzes existing results.
    It does not install, modify or remove packages.
    """

    packages = scanner_report.get("results", [])
    attacks = attack_report.get("results", [])

    # Dependency statistics
    total_packages = scanner_report.get("total_packages", 0)

    vulnerable_packages = sum(
        1 for package in packages
        if package.get("vulnerability_status") == "Vulnerable"
    )

    total_vulnerabilities = sum(
        len(package.get("vulnerabilities", []))
        for package in packages
    )

    suspicious_packages = sum(
        1 for package in packages
        if package.get("typosquatting_status") == "Suspicious package name"
    )

    high_risk_packages = sum(
        1 for package in packages
        if package.get("risk_level") == "High"
    )

    medium_risk_packages = sum(
        1 for package in packages
        if package.get("risk_level") == "Medium"
    )

    low_risk_packages = sum(
        1 for package in packages
        if package.get("risk_level") == "Low"
    )

    safe_packages = sum(
        1 for package in packages
        if package.get("risk_level") == "Safe"
    )

    # Attack statistics
    attacks_detected = attack_report.get("attacks_detected", 0)

    blocked_attacks = attack_report.get("blocked", 0)

    quarantined_attacks = attack_report.get("quarantined", 0)

    # Count unresolved dependency versions
    unresolved_dependencies = sum(
        1 for resolution in scanner_report.get(
            "dependency_resolutions", []
        )
        if resolution.get("status") == "Resolution failed"
    )

    invalid_requirements = len(
        scanner_report.get("invalid_requirements", [])
    )

    # Calculate overall project risk
    if vulnerable_packages > 0 or suspicious_packages > 0:
        overall_risk = "High"

    elif attacks_detected > 0 or unresolved_dependencies > 0:
        overall_risk = "Medium"

    elif invalid_requirements > 0:
        overall_risk = "Low"

    else:
        overall_risk = "Safe"

    return {
        "summary": {
            "total_packages": total_packages,
            "vulnerable_packages": vulnerable_packages,
            "total_vulnerabilities": total_vulnerabilities,
            "suspicious_packages": suspicious_packages,
            "high_risk_packages": high_risk_packages,
            "medium_risk_packages": medium_risk_packages,
            "low_risk_packages": low_risk_packages,
            "safe_packages": safe_packages,
            "unresolved_dependencies": unresolved_dependencies,
            "invalid_requirements": invalid_requirements
        },

        "attack_summary": {
            "total_simulations": attack_report.get(
                "total_simulations", 0
            ),
            "attacks_detected": attacks_detected,
            "blocked": blocked_attacks,
            "quarantined": quarantined_attacks
        },

        "overall_risk": overall_risk,

        "dependency_results": packages,

        "attack_results": attacks
    }
