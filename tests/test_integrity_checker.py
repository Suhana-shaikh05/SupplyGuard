
from app.services.integrity_checker import (
    calculate_file_hash,
    compare_file_integrity
)

file_path = "tests/sample_file.txt"

# Calculate original hash
original_hash = calculate_file_hash(file_path)

print("\n========== SUPPLYGUARD INTEGRITY CHECK ==========")

print("Original SHA-256 Hash:")
print(original_hash)

# Check unchanged file
current_hash = calculate_file_hash(file_path)

result = compare_file_integrity(original_hash, current_hash)

print("\nIntegrity Status:", result["status"])
print("Result:", result["integrity"])

# Simulate file modification
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nModified content for testing.")

# Calculate new hash
modified_hash = calculate_file_hash(file_path)

print("\nModified SHA-256 Hash:")
print(modified_hash)

result = compare_file_integrity(original_hash, modified_hash)

print("\nAfter Modification:")
print("Integrity Status:", result["status"])
print("Result:", result["integrity"])
