
import hashlib
import pytest

from app.services.integrity_checker import (
    calculate_file_hash,
    compare_file_integrity
)


def test_calculate_file_hash(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("SupplyGuard Testing", encoding="utf-8")

    expected_hash = hashlib.sha256(
        b"SupplyGuard Testing"
    ).hexdigest()

    result = calculate_file_hash(str(file_path))

    assert result == expected_hash


def test_calculate_file_hash_missing_file(tmp_path):
    file_path = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):
        calculate_file_hash(str(file_path))


def test_compare_unchanged_file():
    original_hash = "abc123"
    current_hash = "abc123"

    result = compare_file_integrity(
        original_hash,
        current_hash
    )

    assert result["status"] == "File is unchanged"
    assert result["integrity"] == "Verified"


def test_compare_modified_file():
    original_hash = "abc123"
    current_hash = "xyz789"

    result = compare_file_integrity(
        original_hash,
        current_hash
    )

    assert result["status"] == "File has been modified"
    assert result["integrity"] == "Warning"
