
from app.services.attack_simulator.typosquatting_attack import (
    simulate_typosquatting_attack
)

from app.services.attack_simulator.dependency_confusion import (
    simulate_dependency_confusion
)

from app.services.attack_simulator.compromised_update import (
    simulate_compromised_update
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

    return {
        "total_simulations": 3,
        "results": [
            typosquatting,
            dependency_confusion,
            compromised_update
        ]
    }
