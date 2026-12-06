
from app.services.sbom_validator import validate_sbom


file_path = "reports/supplyguard_sbom.json"

result = validate_sbom(file_path)

print("\n========== SUPPLYGUARD SBOM VALIDATION ==========")

print("File:", file_path)
print("Validation Status:", "VALID" if result["valid"] else "INVALID")

print("Total Components:", result["total_components"])

if result["errors"]:
    print("\nValidation Errors:")

    for error in result["errors"]:
        print("-", error)

else:
    print("\nSBOM structure is valid!")
