
import hashlib
import os


def calculate_file_hash(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError("File not found")

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def compare_file_integrity(original_hash, current_hash):

    if original_hash == current_hash:
        return {
            "status": "File is unchanged",
            "integrity": "Verified"
        }

    return {
        "status": "File has been modified",
        "integrity": "Warning"
    }
