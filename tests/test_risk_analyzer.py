
from app.services.risk_analyzer import calculate_risk


def test_safe_package():
    vulnerability = {
        "package": "flask",
        "status": "No known vulnerabilities found"
    }

    typosquatting = {
        "status": "Trusted package name"
    }

    result = calculate_risk(vulnerability, typosquatting)

    assert result["package"] == "flask"
    assert result["risk_score"] == 0
    assert result["risk_level"] == "Safe"
    assert "No issues detected by current checks" in result["reasons"]


def test_suspicious_package():
    vulnerability = {
        "package": "reqeusts",
        "status": "Needs exact version"
    }

    typosquatting = {
        "status": "Suspicious package name"
    }

    result = calculate_risk(vulnerability, typosquatting)

    assert result["package"] == "reqeusts"
    assert result["risk_score"] == 60
    assert result["risk_level"] == "Medium"
    assert len(result["reasons"]) == 2


def test_vulnerable_package():
    vulnerability = {
        "package": "example",
        "status": "Vulnerable"
    }

    typosquatting = {
        "status": "No close name match found"
    }

    result = calculate_risk(vulnerability, typosquatting)

    assert result["package"] == "example"
    assert result["risk_score"] == 60
    assert result["risk_level"] == "Medium"
    assert len(result["reasons"]) == 2


def test_risk_score_is_capped_at_100():
    vulnerability = {
        "package": "example",
        "status": "Vulnerable"
    }

    typosquatting = {
        "status": "Suspicious package name"
    }

    result = calculate_risk(vulnerability, typosquatting)

    assert result["risk_score"] == 100
    assert result["risk_level"] == "High"
