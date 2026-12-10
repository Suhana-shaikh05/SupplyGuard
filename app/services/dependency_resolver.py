
import sys
from urllib.parse import quote

import requests

from packaging.specifiers import InvalidSpecifier, SpecifierSet
from packaging.version import InvalidVersion, Version


PYPI_API_URL = "https://pypi.org/pypi/{}/json"
REQUEST_TIMEOUT = 15


def _failure(package_name, requested_version, error):
    return {
        "package": package_name,
        "requested_version": requested_version,
        "version": None,
        "status": "Resolution failed",
        "error": error
    }


def resolve_dependency(package, python_version=None):
    """Resolve a dependency to its latest compatible stable PyPI version."""

    package_name = package.get("name", "").strip()
    requested_version = package.get("version") or ""

    if not package_name:
        return _failure(package_name, requested_version, "Package name is missing")

    if not isinstance(requested_version, str):
        return _failure(package_name, requested_version, "Invalid version constraint")

    if requested_version == "Not specified":
        requested_version = ""

    try:
        specifier = SpecifierSet(requested_version)
    except InvalidSpecifier:
        return _failure(package_name, requested_version, "Invalid version constraint")

    if python_version is None:
        python_version = Version("{}.{}.{}".format(*sys.version_info[:3]))

    try:
        python_version = Version(str(python_version))
    except InvalidVersion:
        return _failure(package_name, requested_version, "Invalid Python version")

    url = PYPI_API_URL.format(quote(package_name, safe=""))

    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)

        if response.status_code == 404:
            return _failure(package_name, requested_version, "Package not found on PyPI")

        response.raise_for_status()
        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("Unexpected PyPI response")

        releases = data.get("releases", {})
        if not isinstance(releases, dict):
            raise ValueError("Invalid PyPI release information")

        compatible_versions = []

        for release_name, files in releases.items():
            try:
                candidate = Version(release_name)
            except InvalidVersion:
                continue

            if candidate.is_prerelease or candidate.is_devrelease:
                continue

            if not specifier.contains(candidate, prereleases=False):
                continue

            if not isinstance(files, list) or not files:
                continue

            for file_info in files:
                if not isinstance(file_info, dict):
                    continue

                if file_info.get("yanked", False):
                    continue

                requires_python = file_info.get("requires_python")

                if requires_python:
                    try:
                        python_specifier = SpecifierSet(requires_python)
                    except InvalidSpecifier:
                        continue

                    if not python_specifier.contains(python_version, prereleases=True):
                        continue

                compatible_versions.append(candidate)
                break

        if not compatible_versions:
            return _failure(
                package_name,
                requested_version,
                "No compatible stable release found"
            )

        resolved_version = str(max(compatible_versions))

        return {
            "package": package_name,
            "requested_version": requested_version or "Not specified",
            "version": resolved_version,
            "status": "Resolved",
            "source": "PyPI"
        }

    except requests.RequestException as error:
        return _failure(
            package_name,
            requested_version,
            "PyPI request failed: {}".format(error)
        )
    except ValueError as error:
        return _failure(package_name, requested_version, str(error))


def resolve_dependencies(packages, python_version=None):
    """Resolve multiple dependencies independently."""

    results = []

    for package in packages:
        results.append(
            resolve_dependency(package, python_version=python_version)
        )

    return results
