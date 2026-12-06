
from app.services.attack_simulator.typosquatting_attack import (
    simulate_typosquatting_attack
)

result = simulate_typosquatting_attack(
    trusted_package="requests",
    fake_package="reqeusts"
)

print("\n========== SUPPLYGUARD ATTACK SIMULATOR ==========")

print("Attack Type:", result["attack_type"])
print("Trusted Package:", result["trusted_package"])
print("Fake Package:", result["fake_package"])
print("Similarity:", result["similarity"])

print("\nAttack Status:", result["detection_status"])

print("\nRecommendation:")
print(result["recommendation"])
