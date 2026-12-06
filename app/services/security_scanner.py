
from app.services.dependency_parser import parse_requirements
from app.services.vulnerability_checker import check_dependencies
from app.services.typosquatting_detector import check_typosquatting
from app.services.risk_analyzer import calculate_risk


def scan_project(file_path):

    # Step 1: Parse dependency file
    parsed_data = parse_requirements(file_path)

    packages = parsed_data["packages"]

    # Step 2: Check vulnerabilities
    vulnerability_results = check_dependencies(packages)

    final_results = []

    # Step 3: Check suspicious package names
    for vulnerability in vulnerability_results:

        package_name = vulnerability["package"]

        typosquatting_result = check_typosquatting(package_name)

        # Step 4: Calculate risk
        risk_result = calculate_risk(
            vulnerability,
            typosquatting_result
        )

        # Combine all results
        final_results.append({
            "package": package_name,
            "version": vulnerability["version"],
            "vulnerability_status": vulnerability["status"],
            "vulnerabilities": vulnerability["vulnerabilities"],
            "typosquatting_status": typosquatting_result["status"],
            "similar_to": typosquatting_result["similar_to"],
            "risk_score": risk_result["risk_score"],
            "risk_level": risk_result["risk_level"],
            "reasons": risk_result["reasons"]
        })

    return {
        "total_packages": len(packages),
        "invalid_requirements": parsed_data["errors"],
        "results": final_results
    }
