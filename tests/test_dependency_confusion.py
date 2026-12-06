
from app.services.attack_simulator.dependency_confusion import (
    simulate_dependency_confusion
)

result = simulate_dependency_confusion(
    package_name="company-utils",
    internal_version=1.0,
    public_version=2.0,
    expected_source="private",
    actual_source="public"
)

print("\n========== DEPENDENCY CONFUSION SIMULATION ==========")

print("Attack Type:", result["attack_type"])
print("Package:", result["package"])
print("Internal Version:", result["internal_version"])
print("Public Version:", result["public_version"])
print("Expected Source:", result["expected_source"])
print("Actual Source:", result["actual_source"])

print("\nAttack Status:", result["status"])
print("\nRecommendation:")
print(result["recommendation"])
