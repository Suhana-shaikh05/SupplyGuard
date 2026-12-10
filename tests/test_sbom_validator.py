import json
import uuid

from app.services.sbom_validator import validate_sbom


def create_valid_sbom():
    """Create a minimal valid CycloneDX SBOM for testing."""
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "serialNumber": "urn:uuid:" + str(uuid.uuid4()),
        "version": 1,
        "metadata": {
            "timestamp": "2026-12-06T10:00:00Z",
            "component": {
                "type": "application",
                "name": "SupplyGuard",
                "version": "1.0.0"
            }
        },
        "components": [
            {
                "type": "library",
                "name": "Flask",
                "version": "3.1.3",
                "purl": "pkg:pypi/flask@3.1.3",
                "properties": [
                    {
                        "name": "supplyguard:requirement",
                        "value": "==3.1.3"
                    }
                ]
            }
        ]
    }


def write_sbom(tmp_path, data):
    """Write test SBOM data to a temporary JSON file."""
    file_path = tmp_path / "test_sbom.json"
    file_path.write_text(json.dumps(data), encoding="utf-8")
    return str(file_path)


def test_valid_sbom(tmp_path):
    file_path = write_sbom(tmp_path, create_valid_sbom())

    result = validate_sbom(file_path)

    assert result["valid"] is True
    assert result["errors"] == []
    assert result["total_components"] == 1


def test_missing_sbom_file(tmp_path):
    file_path = str(tmp_path / "missing.json")

    result = validate_sbom(file_path)

    assert result["valid"] is False
    assert "SBOM file not found" in result["errors"]
    assert result["total_components"] == 0


def test_invalid_json_file(tmp_path):
    file_path = tmp_path / "invalid.json"
    file_path.write_text("{invalid json}", encoding="utf-8")

    result = validate_sbom(str(file_path))

    assert result["valid"] is False
    assert "Invalid JSON format" in result["errors"]


def test_sbom_root_must_be_object(tmp_path):
    file_path = tmp_path / "array.json"
    file_path.write_text("[]", encoding="utf-8")

    result = validate_sbom(str(file_path))

    assert result["valid"] is False
    assert "JSON root must be an object" in result["errors"]


def test_invalid_cyclonedx_format(tmp_path):
    sbom = create_valid_sbom()
    sbom["bomFormat"] = "OtherFormat"

    file_path = write_sbom(tmp_path, sbom)
    result = validate_sbom(file_path)

    assert result["valid"] is False
    assert "Invalid or missing bomFormat" in result["errors"]


def test_unsupported_specification_version(tmp_path):
    sbom = create_valid_sbom()
    sbom["specVersion"] = "2.0"

    file_path = write_sbom(tmp_path, sbom)
    result = validate_sbom(file_path)

    assert result["valid"] is False
    assert "Unsupported or missing CycloneDX version" in result["errors"]


def test_invalid_component_name(tmp_path):
    sbom = create_valid_sbom()
    sbom["components"][0]["name"] = ""

    file_path = write_sbom(tmp_path, sbom)
    result = validate_sbom(file_path)

    assert result["valid"] is False
    assert any("Missing package name" in error for error in result["errors"])


def test_invalid_component_properties(tmp_path):
    sbom = create_valid_sbom()
    sbom["components"][0]["properties"] = "invalid"

    file_path = write_sbom(tmp_path, sbom)
    result = validate_sbom(file_path)

    assert result["valid"] is False
    assert any("Properties must be a list" in error for error in result["errors"])