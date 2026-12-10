
from unittest.mock import patch, Mock

from app.services.dependency_resolver import (
    resolve_dependency,
    resolve_dependencies
)


def mock_pypi_response():
    response = Mock()
    response.status_code = 200

    response.json.return_value = {
        "releases": {
            "1.0": [
                {
                    "yanked": False,
                    "requires_python": ">=3.8"
                }
            ],
            "1.5": [
                {
                    "yanked": True
                }
            ],
            "2.0": [
                {
                    "yanked": False,
                    "requires_python": ">=3.13"
                }
            ]
        }
    }

    return response


@patch("app.services.dependency_resolver.requests.get")
def test_resolves_compatible_version(mock_get):
    mock_get.return_value = mock_pypi_response()

    result = resolve_dependency(
        {"name": "sample-package", "version": ">=1.0"},
        python_version="3.12"
    )

    assert result["status"] == "Resolved"
    assert result["version"] == "1.0"


def test_rejects_invalid_constraint():
    result = resolve_dependency({
        "name": "sample-package",
        "version": "invalid-version"
    })

    assert result["status"] == "Resolution failed"


@patch("app.services.dependency_resolver.requests.get")
def test_resolves_multiple_dependencies(mock_get):
    mock_get.return_value = mock_pypi_response()

    packages = [
        {"name": "sample-package", "version": ">=1.0"},
        {"name": "another-package", "version": ">=1.0"}
    ]

    results = resolve_dependencies(
        packages,
        python_version="3.12"
    )

    assert len(results) == 2
    assert all(
        result["status"] == "Resolved"
        for result in results
    )
