
from app.services.attack_simulator.attack_manager import (
    run_all_simulations
)


report = run_all_simulations()

print("\n========== SUPPLYGUARD ATTACK SIMULATION REPORT ==========")

print("Total Simulations:", report["total_simulations"])

for result in report["results"]:

    print("\n----------------------------------")

    print("Attack Type:", result["attack_type"])

    print("Package:", result.get(
        "package",
        result.get("fake_package")
    ))

    print("Status:", result.get(
        "status",
        result.get("detection_status")
    ))

    print("Recommendation:", result["recommendation"])

print("\n========== SIMULATION COMPLETED ==========")
