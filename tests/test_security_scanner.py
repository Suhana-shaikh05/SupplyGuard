from app.services.security_scanner import scan_project


results = scan_project("tests/sample_requirements.txt")

print("\n========== SUPPLYGUARD SECURITY REPORT ==========")

print("\nTotal Packages:", results["total_packages"])

for package in results["results"]:

    print("\n--------------------------------")
    print("Package:", package["package"])
    print("Version:", package["version"])

    print("Vulnerability:", package["vulnerability_status"])
    print("Typosquatting:", package["typosquatting_status"])

    print("Risk Score:", package["risk_score"], "/ 100")
    print("Risk Level:", package["risk_level"])

    print("Reasons:")

    for reason in package["reasons"]:
        print("-", reason)

print("\nInvalid Requirements:")

for error in results["invalid_requirements"]:
    print(error)
