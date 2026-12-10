
from app.services.typosquatting_detector import (
    check_typosquatting,
    normalize_name
)


def test_trusted_package():
    result = check_typosquatting("requests")

    assert result["package"] == "requests"
    assert result["status"] == "Trusted package name"
    assert result["similar_to"] == "requests"
    assert result["similarity"] == 1.0


def test_suspicious_package_name():
    result = check_typosquatting("reqeusts")

    assert result["status"] == "Suspicious package name"
    assert result["similar_to"] == "requests"
    assert result["similarity"] >= 0.80


def test_unknown_package_name():
    result = check_typosquatting("unknownpackage")

    assert result["status"] == "No close name match found"
    assert result["similar_to"] is None
    assert result["similarity"] == 0.0


def test_package_name_normalization():
    assert normalize_name("my-package") == "mypackage"
    assert normalize_name("my_package") == "mypackage"
    assert normalize_name("my.package") == "mypackage"


def test_trusted_package_with_different_formatting():
    result = check_typosquatting("scikit_learn")

    assert result["status"] == "Trusted package name"
    assert result["similar_to"] == "scikit-learn"
    assert result["similarity"] == 1.0
