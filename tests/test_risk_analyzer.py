
from app.services.risk_analyzer import calculate_risk

# Test case 1: Safe package
vulnerability_1 = {
    "package": "flask",
    "status": "No known vulnerabilities found"
}

typosquatting_1 = {
    "status": "Trusted package name"
}

# Test case 2: Suspicious package
vulnerability_2 = {
    "package": "reqeusts",
    "status": "Needs exact version"
}

typosquatting_2 = {
    "status": "Suspicious package name"
}

# Test case 3: Vulnerable package
vulnerability_3 = {
    "package": "example",
    "status": "Vulnerable"
}

typosquatting_3 = {
    "status": "No close name match found"
}

test_cases = [
    (vulnerability_1, typosquatting_1),
    (vulnerability_2, typosquatting_2),
    (vulnerability_3, typosquatting_3)
]

print("\n========== SUPPLYGUARD RISK ANALYSIS ==========")

for vulnerability, typosquatting in test_cases:

    result = calculate_risk(vulnerability, typosquatting)

    print("\nPackage:", result["package"])
    print("Risk Score:", result["risk_score"], "/ 100")
    print("Risk Level:", result["risk_level"])
    print("Reasons:")

    for reason in result["reasons"]:
        print("-", reason)
