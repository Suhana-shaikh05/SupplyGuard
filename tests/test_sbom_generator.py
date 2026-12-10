
import json

from app.services.sbom_generator import generate_sbom


def create_requirements_file(tmp_path, content):
    file_path = tmp_path / "requirements.txt"
    file_path.write_text(content, encoding="utf-8")
    return file_path


def test_sbom_generation(tmp_path):
    requirements = create_requirements_file(
        tmp_path,
        "Flask==3.1.3\nrequests>=2.30\nnumpy\n"
    )

    output_path = tmp_path / "sbom.json"

    result = generate_sbom(str(requirements), str(output_path))

    assert output_path.exists()
    assert result["total_components"] == 3
    assert result["invalid_requirements"] == []


def test_sbom_cyclonedx_format(tmp_path):
    requirements = create_requirements_file(
        tmp_path,
        "Flask==3.1.3\n"
    )

    output_path = tmp_path / "sbom.json"

    generate_sbom(str(requirements), str(output_path))

    with open(output_path, encoding="utf-8") as file:
        sbom = json.load(file)

    assert sbom["bomFormat"] == "CycloneDX"
    assert sbom["specVersion"] == "1.6"
    assert sbom["metadata"]["component"]["name"] == "SupplyGuard"


def test_exact_package_version(tmp_path):
    requirements = create_requirements_file(
        tmp_path,
        "Flask==3.1.3\n"
    )

    output_path = tmp_path / "sbom.json"

    generate_sbom(str(requirements), str(output_path))

    with open(output_path, encoding="utf-8") as file:
        sbom = json.load(file)

    component = sbom["components"][0]

    assert component["name"] == "Flask"
    assert component["version"] == "3.1.3"
    assert component["purl"] == "pkg:pypi/flask@3.1.3"


def test_version_constraint_is_not_treated_as_exact_version(tmp_path):
    requirements = create_requirements_file(
        tmp_path,
        "requests>=2.30\n"
    )

    output_path = tmp_path / "sbom.json"

    generate_sbom(str(requirements), str(output_path))

    with open(output_path, encoding="utf-8") as file:
        sbom = json.load(file)

    component = sbom["components"][0]

    assert "version" not in component
    assert component["purl"] == "pkg:pypi/requests"
    assert component["properties"][0]["value"] == ">=2.30"


def test_invalid_requirements_are_reported(tmp_path):
    requirements = create_requirements_file(
        tmp_path,
        "Flask==3.1.3\ninvalid package name\n"
    )

    output_path = tmp_path / "sbom.json"

    result = generate_sbom(str(requirements), str(output_path))

    assert result["total_components"] == 1
    assert len(result["invalid_requirements"]) == 1
    assert result["invalid_requirements"][0]["content"] == "invalid package name"
    assert result["invalid_requirements"][0]["error"] == "Invalid requirement format"
