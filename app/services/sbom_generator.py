
import json
import uuid
from datetime import datetime, timezone

from app.services.dependency_parser import parse_requirements


def generate_sbom(file_path, output_path):

    parsed_data = parse_requirements(file_path)

    components = []

    for package in parsed_data["packages"]:

        package_name = package["name"]

        version_requirement = package["version"] or ""

        normalized_name = (
            package_name.lower().replace("_", "-")
        )

        component = {
            "type": "library",
            "name": package_name
        }

        # Exact version pin
        if version_requirement.startswith("=="):

            exact_version = version_requirement[2:]

            component["version"] = exact_version

            component["purl"] = (
                "pkg:pypi/"
                + normalized_name
                + "@"
                + exact_version
            )

            component["properties"] = [
                {
                    "name": "supplyguard:requirement",
                    "value": version_requirement
                }
            ]

        else:

            # Do not treat a version constraint as an installed version.
            component["purl"] = (
                "pkg:pypi/" + normalized_name
            )

            component["properties"] = [
                {
                    "name": "supplyguard:requirement",
                    "value": (
                        version_requirement
                        if version_requirement
                        else "Unpinned"
                    )
                }
            ]

        components.append(component)

    # Generate unique SBOM serial number
    unique_serial_number = "urn:uuid:" + str(uuid.uuid4())

    sbom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "serialNumber": unique_serial_number,
        "version": 1,

        "metadata": {
            "timestamp": datetime.now(timezone.utc).isoformat(),

            "component": {
                "type": "application",
                "name": "SupplyGuard",
                "version": "1.0.0"
            }
        },

        "components": components
    }

    # Save SBOM JSON
    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            sbom,
            file,
            indent=4
        )

    return {
        "output_file": output_path,
        "total_components": len(components),
        "invalid_requirements": parsed_data["errors"]
    }
