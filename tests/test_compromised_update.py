
from app.services.attack_simulator.compromised_update import (
    simulate_compromised_update
)

result = simulate_compromised_update(
    package_name="sample-library",
    old_version="1.0",
    new_version="2.0",
    original_content="Normal package code",
    updated_content="Normal package code with suspicious changes"
)

print("\n========== COMPROMISED UPDATE SIMULATION ==========")

print("Package:", result["package"])
print("Old Version:", result["old_version"])
print("New Version:", result["new_version"])

print("\nOriginal Hash:", result["original_hash"])
print("Updated Hash:", result["updated_hash"])

print("\nUpdate Status:", result["status"])

print("\nRecommendation:")
print(result["recommendation"])
