
from app.services.sbom_generator import generate_sbom

result = generate_sbom(
    "tests/sample_requirements.txt",
    "reports/supplyguard_sbom.json"
)

print("\n========== SUPPLYGUARD SBOM GENERATOR ==========")

print("Output File:", result["output_file"])
print("Total Components:", result["total_components"])

print("\nInvalid Requirements:")

for error in result["invalid_requirements"]:
    print(error)

print("\nSBOM generated successfully!")
