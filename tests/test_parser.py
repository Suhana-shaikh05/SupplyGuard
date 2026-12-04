from app.services.dependency_parser import parse_requirements

result = parse_requirements("tests/sample_requirements.txt")

print("\n=== SUPPLYGUARD DEPENDENCY SCANNER ===")

print("\nDetected Packages:")

for package in result["packages"]:
    print(package)

print("\nInvalid Requirements:")

for error in result["errors"]:
    print(error)