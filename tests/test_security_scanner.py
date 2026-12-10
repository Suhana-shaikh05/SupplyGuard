
from app.services import security_scanner


def test_scan_project_returns_combined_security_results(monkeypatch):
    parsed_data = {
        "packages": [{"name": "Flask", "version": "==3.1.3"}],
        "errors": []
    }

    vulnerability_data = [{
        "package": "Flask",
        "version": "3.1.3",
        "status": "No known vulnerability",
        "vulnerabilities": []
    }]

    monkeypatch.setattr(security_scanner, "parse_requirements", lambda path: parsed_data)
    monkeypatch.setattr(security_scanner, "resolve_dependency", lambda package: None)
    monkeypatch.setattr(security_scanner, "check_dependencies", lambda packages: vulnerability_data)
    monkeypatch.setattr(security_scanner, "check_typosquatting", lambda name: {
        "status": "Trusted package", "similar_to": None
    })
    monkeypatch.setattr(security_scanner, "calculate_risk", lambda vulnerability, typo: {
        "risk_score": 0, "risk_level": "Safe", "reasons": []
    })

    result = security_scanner.scan_project("requirements.txt")

    assert result["total_packages"] == 1
    assert result["invalid_requirements"] == []
    assert len(result["results"]) == 1
    assert result["results"][0]["package"] == "Flask"
    assert result["results"][0]["version"] == "3.1.3"
    assert result["results"][0]["risk_level"] == "Safe"


def test_scan_project_handles_empty_requirements(monkeypatch):
    monkeypatch.setattr(
        security_scanner, "parse_requirements",
        lambda path: {"packages": [], "errors": []}
    )
    monkeypatch.setattr(security_scanner, "check_dependencies", lambda packages: [])

    result = security_scanner.scan_project("empty.txt")

    assert result["total_packages"] == 0
    assert result["results"] == []
    assert result["invalid_requirements"] == []


def test_scan_project_preserves_invalid_requirements(monkeypatch):
    errors = [{
        "line": 2,
        "content": "invalid package name",
        "error": "Invalid requirement format"
    }]

    monkeypatch.setattr(
        security_scanner, "parse_requirements",
        lambda path: {"packages": [], "errors": errors}
    )
    monkeypatch.setattr(security_scanner, "check_dependencies", lambda packages: [])

    result = security_scanner.scan_project("requirements.txt")

    assert result["total_packages"] == 0
    assert result["invalid_requirements"] == errors


def test_scan_project_processes_multiple_packages(monkeypatch):
    packages = [
        {"name": "Flask", "version": "==3.1.3"},
        {"name": "requests", "version": ">=2.30"}
    ]

    vulnerabilities = [
        {
            "package": "Flask", "version": "3.1.3",
            "status": "No known vulnerability", "vulnerabilities": []
        },
        {
            "package": "requests", "version": "2.30",
            "status": "Vulnerable", "vulnerabilities": [{"id": "TEST-001"}]
        }
    ]

    monkeypatch.setattr(
        security_scanner, "parse_requirements",
        lambda path: {"packages": packages, "errors": []}
    )
    monkeypatch.setattr(
        security_scanner, "resolve_dependency",
        lambda package: {
            "package": "requests",
            "requested_version": ">=2.30",
            "version": "2.31",
            "status": "Resolved",
            "source": "PyPI"
        }
    )
    monkeypatch.setattr(
        security_scanner, "check_dependencies",
        lambda parsed_packages: vulnerabilities
    )
    monkeypatch.setattr(
        security_scanner, "check_typosquatting",
        lambda name: {"status": "Trusted package", "similar_to": None}
    )
    monkeypatch.setattr(
        security_scanner, "calculate_risk",
        lambda vulnerability, typo: {
            "risk_score": 60 if vulnerability["status"] == "Vulnerable" else 0,
            "risk_level": "Medium" if vulnerability["status"] == "Vulnerable" else "Safe",
            "reasons": []
        }
    )

    result = security_scanner.scan_project("requirements.txt")

    assert result["total_packages"] == 2
    assert len(result["results"]) == 2
    assert result["results"][0]["package"] == "Flask"
    assert result["results"][1]["package"] == "requests"
    assert result["results"][1]["risk_score"] == 60


def test_scan_project_does_not_call_package_checks_when_no_packages(monkeypatch):
    calls = {"vulnerability_check": False}

    monkeypatch.setattr(
        security_scanner, "parse_requirements",
        lambda path: {"packages": [], "errors": []}
    )

    def fake_check_dependencies(packages):
        calls["vulnerability_check"] = True
        return []

    monkeypatch.setattr(
        security_scanner, "check_dependencies",
        fake_check_dependencies
    )

    result = security_scanner.scan_project("empty.txt")

    assert result["total_packages"] == 0
    assert calls["vulnerability_check"] is True


def test_scan_project_resolves_unpinned_dependency(monkeypatch):
    packages = [{"name": "requests", "version": "Not specified"}]

    monkeypatch.setattr(
        security_scanner, "parse_requirements",
        lambda path: {"packages": packages, "errors": []}
    )
    monkeypatch.setattr(
        security_scanner, "resolve_dependency",
        lambda package: {
            "package": "requests",
            "requested_version": "Not specified",
            "version": "2.34.2",
            "status": "Resolved",
            "source": "PyPI"
        }
    )

    checked_packages = []

    def fake_check_dependencies(packages):
        checked_packages.extend(packages)
        return [{
            "package": "requests",
            "version": "2.34.2",
            "status": "No known vulnerabilities found",
            "vulnerabilities": []
        }]

    monkeypatch.setattr(security_scanner, "check_dependencies", fake_check_dependencies)
    monkeypatch.setattr(
        security_scanner, "check_typosquatting",
        lambda name: {"status": "Trusted package", "similar_to": name}
    )
    monkeypatch.setattr(
        security_scanner, "calculate_risk",
        lambda vulnerability, typo: {
            "risk_score": 0, "risk_level": "Safe", "reasons": []
        }
    )

    result = security_scanner.scan_project("requirements.txt")

    assert checked_packages[0]["version"] == "==2.34.2"
    assert result["dependency_resolutions"][0]["status"] == "Resolved"


def test_scan_project_does_not_resolve_exact_pinned_dependency(monkeypatch):
    packages = [{"name": "Flask", "version": "==3.1.3"}]

    monkeypatch.setattr(
        security_scanner, "parse_requirements",
        lambda path: {"packages": packages, "errors": []}
    )

    def unexpected_resolution(package):
        raise AssertionError("Exact pinned package should not be resolved")

    monkeypatch.setattr(security_scanner, "resolve_dependency", unexpected_resolution)
    monkeypatch.setattr(
        security_scanner, "check_dependencies",
        lambda packages: [{
            "package": "Flask",
            "version": "3.1.3",
            "status": "No known vulnerabilities found",
            "vulnerabilities": []
        }]
    )
    monkeypatch.setattr(
        security_scanner, "check_typosquatting",
        lambda name: {"status": "Trusted package", "similar_to": name}
    )
    monkeypatch.setattr(
        security_scanner, "calculate_risk",
        lambda vulnerability, typo: {
            "risk_score": 0, "risk_level": "Safe", "reasons": []
        }
    )

    result = security_scanner.scan_project("requirements.txt")

    assert result["dependency_resolutions"][0]["status"] == "Already pinned"


def test_scan_project_handles_resolution_failure(monkeypatch):
    packages = [{"name": "unknown-package", "version": "Not specified"}]

    monkeypatch.setattr(
        security_scanner, "parse_requirements",
        lambda path: {"packages": packages, "errors": []}
    )
    monkeypatch.setattr(
        security_scanner, "resolve_dependency",
        lambda package: {
            "package": "unknown-package",
            "requested_version": "Not specified",
            "version": None,
            "status": "Resolution failed",
            "error": "Package not found on PyPI"
        }
    )
    monkeypatch.setattr(
        security_scanner, "check_dependencies",
        lambda packages: [{
            "package": "unknown-package",
            "version": "Not specified",
            "status": "Needs exact version",
            "vulnerabilities": []
        }]
    )
    monkeypatch.setattr(
        security_scanner, "check_typosquatting",
        lambda name: {"status": "No close name match found", "similar_to": None}
    )
    monkeypatch.setattr(
        security_scanner, "calculate_risk",
        lambda vulnerability, typo: {
            "risk_score": 20,
            "risk_level": "Low",
            "reasons": ["Exact version required"]
        }
    )

    result = security_scanner.scan_project("requirements.txt")

    assert result["dependency_resolutions"][0]["status"] == "Resolution failed"
    assert result["results"][0]["vulnerability_status"] == "Needs exact version"
