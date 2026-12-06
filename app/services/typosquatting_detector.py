
from difflib import SequenceMatcher


# Common trusted Python packages
TRUSTED_PACKAGES = [
    "requests",
    "flask",
    "django",
    "numpy",
    "pandas",
    "scipy",
    "matplotlib",
    "tensorflow",
    "torch",
    "scikit-learn",
    "beautifulsoup4",
    "sqlalchemy",
    "pytest",
    "pillow",
    "cryptography"
]


def normalize_name(name):
    """Normalize package names for comparison."""
    return name.lower().replace("-", "").replace("_", "").replace(".", "")


def check_typosquatting(package_name):
    normalized_name = normalize_name(package_name)

    for trusted_name in TRUSTED_PACKAGES:

        normalized_trusted = normalize_name(trusted_name)

        # Exact trusted package name
        if normalized_name == normalized_trusted:
            return {
                "package": package_name,
                "status": "Trusted package name",
                "similar_to": trusted_name,
                "similarity": 1.0
            }

        similarity = SequenceMatcher(
            None,
            normalized_name,
            normalized_trusted
        ).ratio()

        if similarity >= 0.80:
            return {
                "package": package_name,
                "status": "Suspicious package name",
                "similar_to": trusted_name,
                "similarity": round(similarity, 2)
            }

    return {
        "package": package_name,
        "status": "No close name match found",
        "similar_to": None,
        "similarity": 0.0
    }
