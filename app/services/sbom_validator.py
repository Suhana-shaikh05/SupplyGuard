
import json
import os
import uuid

from cyclonedx.schema import OutputFormat, SchemaVersion
from cyclonedx.validation import make_schemabased_validator


def validate_sbom(file_path):

    errors = []
    checks = []
    total_components = 0

    def add_check(name, passed, error_message=None):

        checks.append({
            "name": name,
            "passed": passed
        })

        if error_message:
            errors.append(error_message)

    # ==========================================
    # 1. FILE EXISTENCE
    # ==========================================

    if not os.path.isfile(file_path):

        add_check(
            "SBOM file existence",
            False,
            "SBOM file not found"
        )

        return {
            "valid": False,
            "errors": errors,
            "checks": checks,
            "total_components": 0
        }

    add_check("SBOM file existence", True)

    # ==========================================
    # 2. JSON VALIDATION
    # ==========================================

    try:

        with open(file_path, "r", encoding="utf-8") as file:
            raw_data = file.read()

        sbom = json.loads(raw_data)

        add_check("JSON format validation", True)

    except json.JSONDecodeError:

        add_check(
            "JSON format validation",
            False,
            "Invalid JSON format"
        )

        return {
            "valid": False,
            "errors": errors,
            "checks": checks,
            "total_components": 0
        }

    except (OSError, UnicodeDecodeError):

        add_check(
            "JSON format validation",
            False,
            "Unable to read SBOM file"
        )

        return {
            "valid": False,
            "errors": errors,
            "checks": checks,
            "total_components": 0
        }

    # ==========================================
    # 3. ROOT STRUCTURE
    # ==========================================

    if not isinstance(sbom, dict):

        add_check(
            "SBOM root structure",
            False,
            "JSON root must be an object"
        )

        return {
            "valid": False,
            "errors": errors,
            "checks": checks,
            "total_components": 0
        }

    add_check("SBOM root structure", True)

    # ==========================================
    # 4. CYCLONEDX FORMAT
    # ==========================================

    format_valid = sbom.get("bomFormat") == "CycloneDX"

    add_check(
        "CycloneDX format",
        format_valid,
        None if format_valid else "Invalid or missing bomFormat"
    )

    # ==========================================
    # 5. SPECIFICATION VERSION
    # ==========================================

    spec_version = sbom.get("specVersion")

    schema_versions = {
        "1.4": SchemaVersion.V1_4,
        "1.5": SchemaVersion.V1_5,
        "1.6": SchemaVersion.V1_6
    }

    version_valid = spec_version in schema_versions

    add_check(
        "CycloneDX specification version",
        version_valid,
        None if version_valid else "Unsupported or missing CycloneDX version"
    )

    # ==========================================
    # 6. BOM VERSION
    # ==========================================

    bom_version = sbom.get("version")

    bom_version_valid = (
        isinstance(bom_version, int)
        and not isinstance(bom_version, bool)
        and bom_version >= 1
    )

    add_check(
        "BOM version",
        bom_version_valid,
        None if bom_version_valid else "Missing or invalid BOM version"
    )

    # ==========================================
    # 7. SERIAL NUMBER
    # ==========================================

    serial_number = sbom.get("serialNumber")

    serial_valid = False

    if isinstance(serial_number, str):

        if serial_number.startswith("urn:uuid:"):

            try:
                uuid.UUID(serial_number[len("urn:uuid:"):])
                serial_valid = True

            except ValueError:
                pass

    add_check(
        "SBOM serial number",
        serial_valid,
        None if serial_valid else "Missing or invalid SBOM serial number"
    )

    # ==========================================
    # 8. METADATA VALIDATION
    # ==========================================

    metadata = sbom.get("metadata")

    metadata_valid = True

    if not isinstance(metadata, dict):

        metadata_valid = False
        errors.append("Missing or invalid metadata")

    else:

        timestamp = metadata.get("timestamp")

        if not isinstance(timestamp, str) or not timestamp.strip():

            metadata_valid = False
            errors.append("Missing or invalid metadata timestamp")

        application = metadata.get("component")

        if not isinstance(application, dict):

            metadata_valid = False
            errors.append("Missing application component in metadata")

        else:

            if application.get("type") != "application":

                metadata_valid = False
                errors.append("Metadata component type must be application")

            if (
                not isinstance(application.get("name"), str)
                or not application.get("name", "").strip()
            ):

                metadata_valid = False
                errors.append("Missing application component name")

    add_check("Metadata validation", metadata_valid)

    # ==========================================
    # 9. COMPONENT VALIDATION
    # ==========================================

    components = sbom.get("components")

    components_valid = True

    if not isinstance(components, list):

        components_valid = False
        errors.append("Missing or invalid components list")

    else:

        total_components = len(components)

        for index, component in enumerate(components, start=1):

            if not isinstance(component, dict):

                components_valid = False

                errors.append(
                    f"Component {index} must be a JSON object"
                )

                continue

            # Check component type
            if (
                not isinstance(component.get("type"), str)
                or not component.get("type", "").strip()
            ):

                components_valid = False

                errors.append(
                    f"Component {index}: Missing component type"
                )

            # Check component name
            if (
                not isinstance(component.get("name"), str)
                or not component.get("name", "").strip()
            ):

                components_valid = False

                errors.append(
                    f"Component {index}: Missing package name"
                )

            # Check version
            if "version" in component:

                version = component.get("version")

                if not isinstance(version, str) or not version.strip():

                    components_valid = False

                    errors.append(
                        f"Component {index}: Invalid package version"
                    )

            # Check PURL
            if "purl" in component:

                purl = component.get("purl")

                if (
                    not isinstance(purl, str)
                    or not purl.startswith("pkg:")
                ):

                    components_valid = False

                    errors.append(
                        f"Component {index}: Invalid package URL"
                    )

            # Check properties
            if "properties" in component:

                properties = component.get("properties")

                if not isinstance(properties, list):

                    components_valid = False

                    errors.append(
                        f"Component {index}: Properties must be a list"
                    )

                else:

                    for property_item in properties:

                        if (
                            not isinstance(property_item, dict)
                            or not isinstance(
                                property_item.get("name"), str
                            )
                            or not isinstance(
                                property_item.get("value"), str
                            )
                        ):

                            components_valid = False

                            errors.append(
                                f"Component {index}: Invalid property structure"
                            )

                            break

    add_check("Component validation", components_valid)

    # ==========================================
    # 10. OFFICIAL CYCLONEDX SCHEMA VALIDATION
    # ==========================================

    schema_valid = False

    if format_valid and version_valid:

        try:

            validator = make_schemabased_validator(
                OutputFormat.JSON,
                schema_versions[spec_version]
            )

            schema_errors = validator.validate_str(
                raw_data,
                all_errors=True
            )

            if schema_errors is None:

                schema_valid = True

            else:

                for schema_error in schema_errors:

                    errors.append(
                        "CycloneDX schema error: " + str(schema_error)
                    )

        except Exception as error:

            errors.append(
                "CycloneDX schema validation failed: " + str(error)
            )

    else:

        errors.append(
            "Schema validation skipped because the CycloneDX format "
            "or specification version is invalid"
        )

    add_check(
        "Official CycloneDX JSON schema validation",
        schema_valid
    )

    # ==========================================
    # 11. FINAL RESULTS
    # ==========================================

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "checks": checks,
        "total_components": total_components
    }
