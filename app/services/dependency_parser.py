
from packaging.requirements import Requirement, InvalidRequirement


def parse_requirements(file_path):
    packages = []
    errors = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            # Ignore blank lines and comments
            if not line or line.startswith("#"):
                continue

            try:
                requirement = Requirement(line)

                package = {
                    "name": requirement.name,
                    "version": str(requirement.specifier) or "Not specified",
                    "line": line_number
                }

                packages.append(package)

            except InvalidRequirement:
                errors.append({
                    "line": line_number,
                    "content": line,
                    "error": "Invalid requirement format"
                })

    return {
        "packages": packages,
        "errors": errors
    }
