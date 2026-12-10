
from app.services.dependency_parser import parse_requirements
from app.services.dependency_resolver import resolve_dependency
from app.services.vulnerability_checker import check_dependencies
from app.services.typosquatting_detector import check_typosquatting
from app.services.risk_analyzer import calculate_risk


def scan_project(file_path):

    # Step 1: Parse dependency file
    parsed_data = parse_requirements(file_path)
    packages = parsed_data["packages"]

    resolved_packages = []
    resolution_results = []

    # Step 2: Resolve dependencies automatically
    for package in packages:

        version_specifier = package.get("version") or ""

        # Preserve existing exact version pins
        if version_specifier.startswith("=="):

            resolved_packages.append(package)

            resolution_results.append({
                "package": package["name"],
                "requested_version": version_specifier,
                "version": version_specifier[2:].strip(),
                "status": "Already pinned",
                "source": "requirements.txt"
            })

        else:

            resolution = resolve_dependency(package)

            resolution_results.append(resolution)

            if resolution["status"] == "Resolved":

                resolved_packages.append({
                    **package,
                    "version": "==" + resolution["version"]
                })

            else:
                # Keep unresolved packages so the scanner
                # reports that an exact version is needed.
                resolved_packages.append(package)

    # Step 3: Check vulnerabilities
    vulnerability_results = check_dependencies(resolved_packages)

    final_results = []

    # Step 4: Check suspicious package names
    for vulnerability in vulnerability_results:

        package_name = vulnerability["package"]

        typosquatting_result = check_typosquatting(package_name)

        # Step 5: Calculate risk
        risk_result = calculate_risk(
            vulnerability,
            typosquatting_result
        )

        # Combine results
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
        "dependency_resolutions": resolution_results,
        "results": final_results
    }
