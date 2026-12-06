
from app.services.typosquatting_detector import check_typosquatting


test_packages = [
    "requests",
    "reqeusts",
    "flask",
    "flaskk",
    "numpyy",
    "unknownpackage"
]

print("\n========== SUPPLYGUARD TYPOSQUATTING SCAN ==========")

for package in test_packages:
    result = check_typosquatting(package)

    print("\nPackage:", result["package"])
    print("Status:", result["status"])
    print("Similar to:", result["similar_to"])
    print("Similarity:", result["similarity"])
