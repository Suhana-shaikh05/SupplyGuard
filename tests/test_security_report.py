
from app.services.security_report import generate_security_report


def test_security_report_counts_vulnerabilities():

    scanner = {
        "total_packages": 2,
        "invalid_requirements": [],
        "dependency_resolutions": [],
        "results": [
            {
                "package": "requests",
                "vulnerability_status": "Vulnerable",
                "vulnerabilities": [{"id": "TEST-001"}],
                "typosquatting_status": "Trusted package name",
                "risk_level": "High"
            },
            {
                "package": "flask",
                "vulnerability_status": "No known vulnerabilities found",
                "vulnerabilities": [],
                "typosquatting_status": "Trusted package name",
                "risk_level": "Safe"
            }
        ]
    }

    attacks = {
        "total_simulations": 1,
        "attacks_detected": 1,
        "blocked": 1,
        "quarantined": 0,
        "results": []
    }

    report = generate_security_report(scanner, attacks)

    assert report["summary"]["total_packages"] == 2
    assert report["summary"]["vulnerable_packages"] == 1
    assert report["summary"]["total_vulnerabilities"] == 1
    assert report["overall_risk"] == "High"


def test_security_report_counts_suspicious_packages():

    scanner = {
        "total_packages": 1,
        "invalid_requirements": [],
        "dependency_resolutions": [],
        "results": [
            {
                "package": "reqeusts",
                "vulnerability_status": "No known vulnerabilities found",
                "vulnerabilities": [],
                "typosquatting_status": "Suspicious package name",
                "risk_level": "High"
            }
        ]
    }

    attacks = {
        "total_simulations": 0,
        "attacks_detected": 0,
        "blocked": 0,
        "quarantined": 0,
        "results": []
    }

    report = generate_security_report(scanner, attacks)

    assert report["summary"]["suspicious_packages"] == 1
    assert report["overall_risk"] == "High"


def test_security_report_safe_project():

    scanner = {
        "total_packages": 1,
        "invalid_requirements": [],
        "dependency_resolutions": [],
        "results": [
            {
                "package": "flask",
                "vulnerability_status": "No known vulnerabilities found",
                "vulnerabilities": [],
                "typosquatting_status": "Trusted package name",
                "risk_level": "Safe"
            }
        ]
    }

    attacks = {
        "total_simulations": 0,
        "attacks_detected": 0,
        "blocked": 0,
        "quarantined": 0,
        "results": []
    }

    report = generate_security_report(scanner, attacks)

    assert report["overall_risk"] == "Safe"
    assert report["summary"]["safe_packages"] == 1
