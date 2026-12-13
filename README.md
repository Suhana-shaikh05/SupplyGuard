# SupplyGuard
### Software Supply Chain Attack Simulator & Defence Platform

**Secure Software. Protect Dependencies.**

SupplyGuard is a Python-based software supply chain security platform designed to identify dependency-related risks, simulate common supply chain attacks, and provide actionable security insights through a centralized dashboard.

It helps developers understand dependency vulnerabilities, detect suspicious package names, validate software integrity, and generate Software Bills of Materials (SBOMs).

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Risk Classification](#risk-classification)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [Testing](#testing)
- [Application Screenshots](#application-screenshots)
- [Security Considerations](#security-considerations)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## Overview

Modern software applications depend on third-party packages and external libraries. Although these dependencies accelerate development, they can introduce security vulnerabilities and supply chain risks.

SupplyGuard provides a platform to analyse Python dependencies, identify known vulnerabilities, detect potential typosquatting, simulate supply chain attack scenarios, and assess security risks.

The platform combines dependency analysis, attack simulation, integrity verification, SBOM generation, and security reporting into one application.

## Key Features

### 1. Dependency Security Scanner

- Parse Python dependency files.
- Analyse package names and versions.
- Identify known vulnerabilities using the OSV API.
- Retrieve package security information.
- Detect suspicious package names and potential typosquatting.
- Calculate package-level risk scores.
- Display security findings and recommendations.

### 2. Supply Chain Attack Simulator

Simulate common software supply chain attack scenarios:

- Typosquatting attacks.
- Dependency confusion attacks.
- Compromised package update attacks.
- Attack risk assessment.
- Defensive security evaluation.

### 3. Software Bill of Materials (SBOM)

- Generate CycloneDX-compatible SBOM documents.
- Include dependency information.
- Validate generated SBOM files.
- Support software component transparency.

### 4. File Integrity Monitoring

- Generate SHA-256 file hashes.
- Verify file integrity.
- Detect unexpected file modifications.
- Support integrity assessment workflows.

### 5. Security Dashboard

- Monitor total security scans.
- Track analysed packages.
- Display high-, medium-, and low-risk findings.
- Visualize historical scan activity.
- Review recent security assessments.

### 6. Security Reporting

- Generate structured security reports.
- Display vulnerability information.
- Present risk scores and explanations.
- Support security review and documentation.

### 7. Authentication and User Management

- User registration and login.
- Session-based authentication.
- Protected application routes.

### 8. Progressive Web Application

- Responsive user interface.
- Progressive Web App support.
- Installable application experience.

---

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[SupplyGuard Web Interface]
    B --> C[Flask Application]

    C --> D[Dependency Parser]
    D --> E[Vulnerability Checker]
    D --> F[Typosquatting Detector]

    E --> G[Risk Analyzer]
    F --> G

    C --> H[Attack Simulator]
    C --> I[SBOM Generator]
    C --> J[Integrity Checker]

    G --> K[Security Dashboard]
    H --> K
    I --> L[SBOM Output]
    J --> K

    K --> M[SQLite Database]
    E --> N[OSV API]
    F --> O[Package Intelligence]
```

---

## Risk Classification

SupplyGuard calculates risk scores using vulnerability assessment and suspicious package-name detection.

| Risk Level | Score Range | Description |
|---|---:|---|
| Low | 0-49 | Low-risk findings or no significant issues detected |
| Medium | 50-74 | Elevated risk requiring further investigation |
| High | 75-100 | Significant security concerns requiring attention |

**Note:** The backend internally classifies a score of 0 as Safe. The dashboard groups Safe results with the Low category.

---

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Vulnerability Intelligence | OSV API |
| Package Information | PyPI JSON API |
| SBOM Standard | CycloneDX |
| Integrity Algorithm | SHA-256 |
| Testing Framework | Pytest |
| Application Type | Progressive Web Application |

---

## Project Structure

```text
SupplyGuard/
|
|-- app/
|   |-- routes/
|   |
|   |-- services/
|   |   |-- attack_simulator/
|   |   |   |-- attack_manager.py
|   |   |   |-- attack_defense.py
|   |   |   |-- attack_risk_analyzer.py
|   |   |   |-- compromised_update.py
|   |   |   |-- dependency_confusion.py
|   |   |   |-- typosquatting_attack.py
|   |   |
|   |   |-- dependency_parser.py
|   |   |-- dependency_resolver.py
|   |   |-- integrity_checker.py
|   |   |-- risk_analyzer.py
|   |   |-- sbom_generator.py
|   |   |-- sbom_validator.py
|   |   |-- security_report.py
|   |   |-- security_scanner.py
|   |   |-- typosquatting_detector.py
|   |   |-- vulnerability_checker.py
|   |
|   |-- static/
|   |-- templates/
|
|-- instance/
|-- tests/
|-- requirements.txt
|-- requirements-dev.txt
|-- run.py
|-- start_supplyguard.bat
|-- README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.12 or later
- Git
- pip
- A modern web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/Suhana-shaikh05/SupplyGuard.git
```

### Step 2: Navigate to the Project

```bash
cd SupplyGuard
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

For development and testing dependencies:

```bash
pip install -r requirements-dev.txt
```

---

## Running the Application

Start the Flask application:

```bash
python run.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

---

## Testing

SupplyGuard uses Pytest for automated testing.

Run all tests:

```bash
python -m pytest -v
```

Run tests with a concise summary:

```bash
python -m pytest -q
```

---

## Application Screenshots

Add actual application screenshots to `docs/screenshots/` and update the paths below.

### Security Dashboard

![SupplyGuard Security Dashboard](docs/screenshots/dashboard.png)

### Dependency Scanner

![SupplyGuard Dependency Scanner](docs/screenshots/scanner.png)

### Attack Simulator

![SupplyGuard Attack Simulator](docs/screenshots/attack-simulator.png)

---

## Security Considerations

- Vulnerability results depend on available external security intelligence.
- Package-name similarity detection indicates potential risk, not proof of malicious activity.
- Risk scores support security assessment and should not replace professional security audits.
- External API availability may affect vulnerability scan results.
- Dependency updates should be reviewed before production deployment.
- SupplyGuard is intended as a security assessment and educational platform.

---

## Future Enhancements

- GitHub Actions integration.
- Automated dependency monitoring.
- Advanced vulnerability prioritization.
- Support for additional package ecosystems.
- Enhanced attack simulation scenarios.
- Advanced SBOM analysis.
- Security notifications and alerts.
- CI/CD pipeline security integration.

---

## Author

**Suhana Shaikh**

Software Development | Cybersecurity | Python

GitHub: [@Suhana-shaikh05](https://github.com/Suhana-shaikh05)

Project Repository: [SupplyGuard](https://github.com/Suhana-shaikh05/SupplyGuard)

---

## Support

If you find SupplyGuard useful, consider giving the repository a star on GitHub.

**SupplyGuard - Secure Software. Protect Dependencies.**