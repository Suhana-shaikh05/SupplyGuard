
from app.services.attack_simulator.typosquatting_attack import (
    simulate_typosquatting_attack
)

from app.services.attack_simulator.dependency_confusion import (
    simulate_dependency_confusion
)

from app.services.attack_simulator.compromised_update import (
    simulate_compromised_update
)

from app.services.attack_simulator.attack_risk_analyzer import (
    assess_attack_risk
)

from app.services.attack_simulator.attack_defense import (
    apply_defense
)


def run_all_simulations():

    # 1. Typosquatting Attack
    typosquatting = simulate_typosquatting_attack(
        trusted_package="requests",
        fake_package="reqeusts"
    )

    # 2. Dependency Confusion Attack
    dependency_confusion = simulate_dependency_confusion(
        package_name="company-utils",
        internal_version=1.0,
        public_version=2.0,
        expected_source="private",
        actual_source="public"
    )

    # 3. Compromised Package Update
    compromised_update = simulate_compromised_update(
        package_name="sample-library",
        old_version="1.0",
        new_version="2.0",
        original_content="Normal package code",
        updated_content="Normal package code with suspicious changes"
    )

    results = [
        typosquatting,
        dependency_confusion,
        compromised_update
    ]

    # 4. Risk assessment and defence
    for result in results:

        risk_assessment = assess_attack_risk(result)

        defense_result = apply_defense(risk_assessment)

        result["risk_assessment"] = risk_assessment
        result["defense_result"] = defense_result

    # 5. Calculate report statistics
    attacks_detected = sum(
        1 for result in results
        if result.get(
            "attack_detected",
            result.get("content_changed", False)
        )
    )

    blocked = sum(
        1 for result in results
        if result["defense_result"]["defense_status"] == "Blocked"
    )

    quarantined = sum(
        1 for result in results
        if result["defense_result"]["defense_status"] == "Quarantined"
    )

    return {
        "total_simulations": len(results),
        "attacks_detected": attacks_detected,
        "blocked": blocked,
        "quarantined": quarantined,
        "results": results
    }
