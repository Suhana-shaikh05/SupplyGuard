
def calculate_risk(vulnerability_result, typosquatting_result):

    risk_score = 0
    reasons = []

    # 1. Vulnerability assessment
    vulnerability_status = vulnerability_result["status"]

    if vulnerability_status == "Vulnerable":
        risk_score += 75
        reasons.append("Known security vulnerabilities detected")

    elif vulnerability_status == "Needs exact version":
        risk_score += 20
        reasons.append("Exact package version is missing")

    elif vulnerability_status == "Scan failed":
        risk_score += 15
        reasons.append("Vulnerability scan could not be completed")

    # 2. Typosquatting assessment
    typosquatting_status = typosquatting_result["status"]

    if typosquatting_status == "Suspicious package name":
        risk_score += 25
        reasons.append("Package name resembles a trusted package")

    elif typosquatting_status == "No close name match found":
        reasons.append("Package is not in the trusted package list")

    # 3. Keep score within 0-100
    risk_score = min(risk_score, 100)

    # 4. Apply risk thresholds
    if risk_score >= 75:
        risk_level = "High"

    elif risk_score >= 50:
        risk_level = "Medium"

    elif risk_score > 0:
        risk_level = "Low"

    else:
        risk_level = "Safe"

    if not reasons:
        reasons.append("No issues detected by current checks")

    return {
        "package": vulnerability_result["package"],
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons
    }
