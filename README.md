 <div align="center">

# 🛡️ SupplyGuard

### Software Supply Chain Attack Simulator and Defence Platform

**Secure Software. Protect Dependencies.**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![CycloneDX](https://img.shields.io/badge/SBOM-CycloneDX%201.6-5A45FF)](https://cyclonedx.org/)
[![Tests](https://img.shields.io/badge/Tests-56%20Passed-success?logo=pytest&logoColor=white)](#testing)

</div>

---

## 🔍 About

SupplyGuard is a Python-based web application developed to demonstrate software supply chain security threats and provide defensive tools for analysing potential risks in software dependencies.

Modern applications depend on third-party packages and external components. A compromised or misleading dependency can introduce security risks into an application.

SupplyGuard brings several software supply chain security concepts together in one interactive platform through dependency analysis, controlled attack simulations, Software Bill of Materials (SBOM) management, and file integrity verification.

The project is designed as an educational and defensive platform to help users understand selected software supply chain threats and explore techniques used to identify potential risks.

## ✨ Key Features

| Module | Description |
|---|---|
| 🔍 **Dependency Scanner** | Analyses Python dependency files, identifies potential typosquatting risks, checks known vulnerabilities through the OSV database for exact pinned versions, and produces a project-defined risk assessment. |
| ⚠️ **Attack Simulator** | Demonstrates controlled typosquatting, dependency confusion, and compromised package update scenarios without executing malicious packages. |
| 📦 **SBOM Manager** | Generates Software Bill of Materials documents and validates them against the CycloneDX 1.6 format. |
| 🔐 **File Integrity Checker** | Creates and compares SHA-256 file hashes to identify changes in file content. |
| 👤 **User Authentication** | Supports user registration, login, session-based authentication, and protected dashboard access. |
| 📊 **Security Dashboard** | Displays scan statistics, recent scan activity, and navigation to the platform's security modules. |

## 🧩 System Workflow

The following diagram illustrates the main application components and their interactions.

```mermaid
flowchart TD
    U[User] --> UI[SupplyGuard Web Interface]
    UI --> APP[Flask Application]

    APP --> AUTH[Authentication and Sessions]
    APP --> SCAN[Dependency Scanner]
    APP --> SIM[Attack Simulator]
    APP --> SBOM[SBOM Manager]
    APP --> HASH[File Integrity Checker]

    SCAN --> TYPO[Typosquatting Detection]
    SCAN --> OSV[OSV Vulnerability Lookup]
    SCAN --> RISK[Project-Defined Risk Analysis]

    SIM --> T1[Typosquatting Scenario]
    SIM --> T2[Dependency Confusion Scenario]
    SIM --> T3[Compromised Update Scenario]

    SBOM --> CY[CycloneDX 1.6]
    HASH --> SHA[SHA-256 Comparison]

    AUTH --> DB[(SQLite Database)]

    SCAN --> DASH[Security Dashboard]
    SIM --> DASH
    SBOM --> DASH
    HASH --> DASH
```

## 🏗️ Project Architecture

SupplyGuard follows a modular Flask application structure, separating web routes, security services, templates, static assets, and automated tests.

```text
SupplyGuard/
│
├── app/
│   ├── routes/
│   │   ├── auth.py
│   │   └── main.py
│   │
│   ├── services/
│   │   ├── attack_simulator/
│   │   ├── integrity_checker.py
│   │   ├── risk_analyzer.py
│   │   ├── sbom_generator.py
│   │   ├── sbom_validator.py
│   │   ├── security_scanner.py
│   │   ├── typosquatting_detector.py
│   │   └── vulnerability_checker.py
│   │
│   ├── static/
│   ├── templates/
│   ├── database.py
│   └── __init__.py
│
├── tests/
│   ├── test_attack_manager.py
│   ├── test_compromised_update.py
│   ├── test_dependency_confusion.py
│   ├── test_integrity_checker.py
│   ├── test_risk_analyzer.py
│   ├── test_sbom_generator.py
│   ├── test_sbom_validator.py
│   ├── test_security_scanner.py
│   ├── test_typosquatting.py
│   ├── test_typosquatting_attack.py
│   ├── test_vulnerability_checker.py
│   └── sample_requirements.txt
│
├── requirements.txt
├── requirements-dev.txt
├── run.py
├── .gitignore
└── README.md
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML5, CSS3 |
| Database | SQLite |
| Vulnerability Intelligence | OSV API |
| Dependency Parsing | Python Packaging |
| File Integrity | SHA-256 |
| SBOM Standard | CycloneDX 1.6 |
| Automated Testing | Pytest |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12 or later
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Suhana-shaikh05/SupplyGuard.git
```

### Step 2: Navigate to the Project Directory

```bash
cd SupplyGuard
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, use the virtual environment's Python executable directly for the following commands.

### Step 5: Install Application Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python run.py
```

Alternatively, without activating the virtual environment:

```powershell
.\venv\Scripts\python.exe run.py
```

### Step 7: Access SupplyGuard

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Register an account or log in to access the SupplyGuard dashboard.

## 🧪 Testing

SupplyGuard includes an automated Pytest suite covering its security analysis services and attack simulation components.

### Test Results

| Metric | Result |
|---|---:|
| Automated Test Cases | **56** |
| Test Files | **11** |
| Passed | **56** |
| Failed | **0** |

The recorded full test-suite run completed successfully:

```text
56 passed in 1.99s
```

### Step 1: Install Development Dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### Step 2: Run All Tests

```bash
python -m pytest -v
```

### Step 3: Run a Specific Test File

For example:

```bash
python -m pytest -v tests/test_vulnerability_checker.py
```

### Test Coverage Areas

- Attack simulation
- Compromised package update detection
- Dependency confusion detection
- File integrity verification
- Risk analysis
- SBOM generation
- SBOM validation
- Security scanning
- Typosquatting detection
- Vulnerability checking

Tests use temporary files and mocked external API responses where appropriate. The test results demonstrate the behaviour of the tested components; they are not a complete security audit of the application or external services.

## 🔒 Security Considerations and Limitations

- SupplyGuard is an educational project for demonstrating selected software supply chain security concepts. It is not presented as a production security product.
- Attack scenarios are controlled simulations. They do not execute malicious packages or attack external package repositories.
- OSV vulnerability lookups are performed for dependencies with exact pinned versions. Other version constraints may require an exact version before a lookup can be performed.
- Vulnerability findings depend on the availability and coverage of external vulnerability data. A package with no known reported vulnerability is not guaranteed to be safe.
- Typosquatting detection uses a project-defined trusted package list and similarity checks. It is not a comprehensive verification of all packages published on PyPI.
- Risk scores are project-defined indicators, not industry-standard security ratings or certifications.
- A SHA-256 mismatch indicates that file content has changed; it does not by itself establish that the change is malicious.
- Automated tests cover selected application behaviours. Passing tests do not prove that the entire application is free from vulnerabilities.

## 🚀 Future Enhancements

- Expanded dependency risk analysis.
- Additional software supply chain attack scenarios.
- Enhanced SBOM reporting and visualisation.
- More detailed security analytics.
- Expanded automated testing and validation.

## 👩‍💻 Author

**Suhana Shaikh**

Computer Science and Engineering Student

- **GitHub:** [Suhana-shaikh05](https://github.com/Suhana-shaikh05)
- **Project Repository:** [SupplyGuard](https://github.com/Suhana-shaikh05/SupplyGuard)

---

<div align="center">

**🛡️ SupplyGuard — Secure Software. Protect Dependencies.**

</div>