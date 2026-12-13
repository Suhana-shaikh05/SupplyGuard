
def generate_security_report(scanner_report, attack_report):
    """Generate a detailed security report from scanner and attack results."""

    packages = scanner_report.get("results", []) or []
    attacks = attack_report.get("results", []) or []
    resolutions = scanner_report.get("dependency_resolutions", []) or []
    invalid_requirements = scanner_report.get("invalid_requirements", []) or []

    total_packages = scanner_report.get("total_packages", len(packages))

    # --------------------------------------------------
    # 1. Package and vulnerability statistics
    # --------------------------------------------------

    vulnerable_packages = sum(
        1 for package in packages
        if package.get("vulnerability_status") == "Vulnerable"
    )

    total_vulnerabilities = sum(
        len(package.get("vulnerabilities", []) or [])
        for package in packages
    )

    suspicious_packages = sum(
        1 for package in packages
        if package.get("typosquatting_status") == "Suspicious package name"
    )

    risk_distribution = {
        "Safe": sum(1 for p in packages if p.get("risk_level") == "Safe"),
        "Low": sum(1 for p in packages if p.get("risk_level") == "Low"),
        "Medium": sum(1 for p in packages if p.get("risk_level") == "Medium"),
        "High": sum(1 for p in packages if p.get("risk_level") == "High")
    }

    high_risk_packages = risk_distribution["High"]
    medium_risk_packages = risk_distribution["Medium"]
    low_risk_packages = risk_distribution["Low"]
    safe_packages = risk_distribution["Safe"]

    # --------------------------------------------------
    # 2. Attack simulation statistics
    # --------------------------------------------------

    total_simulations = attack_report.get(
        "total_simulations", len(attacks)
    )

    attacks_detected = attack_report.get("attacks_detected", 0)
    blocked_attacks = attack_report.get("blocked", 0)
    quarantined_attacks = attack_report.get("quarantined", 0)

    # --------------------------------------------------
    # 3. Dependency resolution statistics
    # --------------------------------------------------

    already_pinned = sum(
        1 for item in resolutions
        if item.get("status") == "Already pinned"
    )

    automatically_resolved = sum(
        1 for item in resolutions
        if item.get("status") == "Resolved"
    )

    failed_resolutions = sum(
        1 for item in resolutions
        if item.get("status") == "Resolution failed"
    )

    successful_resolutions = already_pinned + automatically_resolved

    needs_exact_version = sum(
        1 for package in packages
        if package.get("vulnerability_status") == "Needs exact version"
    )

    unresolved_dependencies = failed_resolutions

    dependency_resolution_summary = {
        "total": len(resolutions),
        "successful": successful_resolutions,
        "already_pinned": already_pinned,
        "automatically_resolved": automatically_resolved,
        "failed": failed_resolutions,
        "needs_exact_version": needs_exact_version,
        "details": resolutions
    }

    # --------------------------------------------------
    # 4. Overall security score
    # --------------------------------------------------

    risk_level_scores = {
        "Safe": 0,
        "Low": 1,
        "Medium": 50,
        "High": 75
    }

    package_scores = []

    for package in packages:
        score = package.get("risk_score")

        if score is None:
            score = risk_level_scores.get(
                package.get("risk_level", "Safe"), 0
            )

        try:
            score = max(0, min(100, float(score)))
        except (TypeError, ValueError):
            score = 0

        package_scores.append(score)

    if package_scores:
        overall_risk_score = round(
            sum(package_scores) / len(package_scores)
        )
    else:
        overall_risk_score = 0

    # Preserve the existing project risk rules.
    if vulnerable_packages > 0 or suspicious_packages > 0:
        overall_risk_score = max(overall_risk_score, 75)

    elif attacks_detected > 0 or unresolved_dependencies > 0:
        overall_risk_score = max(overall_risk_score, 50)

    elif invalid_requirements:
        overall_risk_score = max(overall_risk_score, 1)

    overall_risk_score = min(overall_risk_score, 100)

    if overall_risk_score >= 75:
        overall_risk = "High"
    elif overall_risk_score >= 50:
        overall_risk = "Medium"
    elif overall_risk_score > 0:
        overall_risk = "Low"
    else:
        overall_risk = "Safe"

    # --------------------------------------------------
    # 5. Detailed package results
    # --------------------------------------------------

    dependency_results = []

    for package in packages:
        dependency_results.append({
            "package": package.get("package", "Unknown"),
            "version": package.get("version", "Not specified"),
            "vulnerability_status": package.get(
                "vulnerability_status", "Not checked"
            ),
            "vulnerabilities": package.get("vulnerabilities", []) or [],
            "typosquatting_status": package.get(
                "typosquatting_status", "Not checked"
            ),
            "similar_to": package.get("similar_to"),
            "risk_score": package.get("risk_score", 0),
            "risk_level": package.get("risk_level", "Safe"),
            "reasons": package.get("reasons", []) or []
        })

    # --------------------------------------------------
    # 6. Attack simulation details
    # --------------------------------------------------

    attack_results = []

    for attack in attacks:
        risk_assessment = attack.get("risk_assessment", {}) or {}
        defense_result = attack.get("defense_result", {}) or {}

        attack_results.append({
            "attack_type": attack.get("attack_type", "Unknown"),
            "detected": attack.get("detected", False),
            "risk_score": risk_assessment.get("risk_score", 0),
            "risk_level": risk_assessment.get("risk_level", "Unknown"),
            "defense_action": risk_assessment.get(
                "defense_action", "Not specified"
            ),
            "defense_status": defense_result.get(
                "status", "Not specified"
            ),
            "defense_message": defense_result.get("message", ""),
            "details": attack
        })

    attack_summary = {
        "total_simulations": total_simulations,
        "attacks_detected": attacks_detected,
        "blocked": blocked_attacks,
        "quarantined": quarantined_attacks,
        "results": attack_results
    }

    # --------------------------------------------------
    # 7. Security recommendations
    # --------------------------------------------------

    recommendations = []

    for package in packages:
        package_name = package.get("package", "Unknown")
        version = package.get("version", "Not specified")

        if package.get("vulnerability_status") == "Vulnerable":
            vulnerabilities = package.get("vulnerabilities", []) or []

            fixed_versions = []

            for vulnerability in vulnerabilities:
                fixed_versions.extend(
                    vulnerability.get("fixed_versions", []) or []
                )

            recommendations.append({
                "priority": "High",
                "title": "Upgrade vulnerable package: " + package_name,
                "description": (
                    "Review the reported vulnerabilities and upgrade "
                    "this package from version " + str(version) + "."
                ),
                "action": (
                    "Use a reported fixed version where available: "
                    + (", ".join(sorted(set(fixed_versions)))
                       if fixed_versions else "Check the package advisory.")
                )
            })

        if package.get("typosquatting_status") == "Suspicious package name":
            recommendations.append({
                "priority": "High",
                "title": "Investigate suspicious package: " + package_name,
                "description": (
                    "The package name resembles another trusted package."
                ),
                "action": (
                    "Verify the package identity and its official source "
                    "before using it."
                )
            })

        if package.get("vulnerability_status") == "Needs exact version":
            recommendations.append({
                "priority": "Medium",
                "title": "Pin dependency version: " + package_name,
                "description": (
                    "An exact package version is needed for a reliable "
                    "vulnerability check."
                ),
                "action": (
                    "Specify an exact version using == in requirements.txt."
                )
            })

    for resolution in resolutions:
        if resolution.get("status") == "Resolution failed":
            recommendations.append({
                "priority": "High",
                "title": (
                    "Resolve dependency: "
                    + str(resolution.get("package", "Unknown"))
                ),
                "description": resolution.get(
                    "error", "Dependency resolution failed."
                ),
                "action": (
                    "Check the package name, version constraint, "
                    "Python compatibility, and PyPI availability."
                )
            })

    if invalid_requirements:
        recommendations.append({
            "priority": "Medium",
            "title": "Correct invalid requirements",
            "description": (
                str(len(invalid_requirements))
                + " invalid requirement entry or entries were detected."
            ),
            "action": (
                "Review and correct the invalid lines in requirements.txt."
            )
        })

    if not recommendations:
        recommendations.append({
            "priority": "Info",
            "title": "No immediate package remediation identified",
            "description": (
                "The current checks did not identify package issues "
                "requiring a recommendation."
            ),
            "action": (
                "Continue monitoring dependencies and updating packages."
            )
        })

    # --------------------------------------------------
    # 8. Findings and final assessment
    # --------------------------------------------------

    findings = []

    if vulnerable_packages:
        findings.append(
            str(vulnerable_packages) + " vulnerable package(s) detected."
        )

    if suspicious_packages:
        findings.append(
            str(suspicious_packages) + " suspicious package name(s) detected."
        )

    if failed_resolutions:
        findings.append(
            str(failed_resolutions) + " dependency resolution(s) failed."
        )

    if needs_exact_version:
        findings.append(
            str(needs_exact_version)
            + " package(s) need an exact version for vulnerability checking."
        )

    if invalid_requirements:
        findings.append(
            str(len(invalid_requirements))
            + " invalid requirement entry or entries detected."
        )

    if attacks_detected:
        findings.append(
            str(attacks_detected) + " simulated attack(s) detected."
        )

    if not findings:
        findings.append(
            "No issues were identified by the current security checks."
        )

    if overall_risk == "High":
        assessment_message = (
            "High-risk findings require priority investigation and remediation."
        )
    elif overall_risk == "Medium":
        assessment_message = (
            "Some security concerns were identified and should be reviewed."
        )
    elif overall_risk == "Low":
        assessment_message = (
            "The project has relatively low risk, but some improvements "
            "are recommended."
        )
    else:
        assessment_message = (
            "The project passed the current checks with no identified risks."
        )

    final_assessment = {
        "status": overall_risk,
        "score": overall_risk_score,
        "message": assessment_message,
        "findings": findings,
        "priority_actions": recommendations
    }

    # --------------------------------------------------
    # 9. Summary
    # --------------------------------------------------

    summary = {
        "total_packages": total_packages,
        "vulnerable_packages": vulnerable_packages,
        "total_vulnerabilities": total_vulnerabilities,
        "suspicious_packages": suspicious_packages,
        "high_risk_packages": high_risk_packages,
        "medium_risk_packages": medium_risk_packages,
        "low_risk_packages": low_risk_packages,
        "safe_packages": safe_packages,
        "unresolved_dependencies": unresolved_dependencies,
        "invalid_requirements": len(invalid_requirements),
        "overall_risk_score": overall_risk_score,
        "risk_distribution": risk_distribution
    }

    return {
        "summary": summary,
        "attack_summary": attack_summary,
        "overall_risk": overall_risk,
        "overall_risk_score": overall_risk_score,
        "dependency_results": dependency_results,
        "attack_results": attack_results,
        "dependency_resolution_summary": dependency_resolution_summary,
        "recommendations": recommendations,
        "risk_distribution": risk_distribution,
        "final_assessment": final_assessment,
        "invalid_requirements": invalid_requirements
    }
