# 🛡️ SupplyGuard

### Software Supply Chain Attack Simulator and Defence Platform

**Secure Software. Protect Dependencies.**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![CycloneDX](https://img.shields.io/badge/SBOM-CycloneDX%201.6-5A45FF)](https://cyclonedx.org/)
[![Tests](https://img.shields.io/badge/Tests-74%20Passed-success?logo=pytest&logoColor=white)](https://github.com/Suhana-shaikh05/SupplyGuard)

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
| 📄 **Security Report** | Generates a consolidated security report based on dependency analysis and project risk results. |

## 🧩 System Workflow

The following diagram illustrates the main application components and their interactions.

```mermaid
flowchart TD
    A[User] --> B[SupplyGuard Web Application]
    B --> C[User Authentication]
    C --> D[Security Dashboard]

    D --> E[Dependency Scanner]
    D --> F[Attack Simulator]
    D --> G[SBOM Manager]
    D --> H[File Integrity Checker]
    D --> I[Security Report]

    E --> J[Dependency Analysis]
    J --> K[Typosquatting Detection]
    J --> L[OSV Vulnerability Checking]
    K --> M[Risk Assessment]
    L --> M

    F --> N[Attack Scenario Simulation]
    N --> O[Defensive Response]

    G --> P[SBOM Generation]
    P --> Q[CycloneDX Validation]

    H --> R[SHA-256 Hash Comparison]

    M --> I
    N --> I
    I --> S[Security Results]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Main programming language |
| Flask | Backend web framework |
| HTML5 | Web page structure |
| CSS3 | User interface and styling |
| JavaScript | Frontend interactions |
| SQLite | Database storage |
| Pytest | Automated testing |
| OSV API | Known vulnerability information |
| PyPI JSON API | Python package version information |
| CycloneDX | SBOM format |
| SHA-256 | File integrity verification |
| Git and GitHub | Version control and project hosting |

## 📁 Project Structure

```text
SupplyGuard/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   └── main.py
│   │
│   ├── services/
│   │   ├── attack_simulator/
│   │   │   ├── attack_manager.py
│   │   │   ├── attack_defense.py
│   │   │   ├── attack_risk_analyzer.py
│   │   │   ├── compromised_update.py
│   │   │   ├── dependency_confusion.py
│   │   │   └── typosquatting_attack.py
│   │   │
│   │   ├── dependency_parser.py
│   │   ├── dependency_resolver.py
│   │   ├── integrity_checker.py
│   │   ├── risk_analyzer.py
│   │   ├── sbom_generator.py
│   │   ├── sbom_validator.py
│   │   ├── security_report.py
│   │   ├── security_scanner.py
│   │   ├── typosquatting_detector.py
│   │   └── vulnerability_checker.py
│   │
│   ├── static/
│   │   └── style.css
│   │
│   └── templates/
│       ├── partials/
│       │   └── sidebar.html
│       ├── index.html
│       ├── login.html
│       ├── register.html
│       ├── scanner.html
│       ├── attack_simulator.html
│       ├── integrity.html
│       ├── sbom.html
│       └── security_report.html
│
├── tests/
│   ├── test_attack_defense.py
│   ├── test_attack_manager.py
│   ├── test_attack_risk_analyzer.py
│   ├── test_compromised_update.py
│   ├── test_dependency_confusion.py
│   ├── test_dependency_resolver.py
│   ├── test_integrity_checker.py
│   ├── test_risk_analyzer.py
│   ├── test_sbom_generator.py
│   ├── test_sbom_validator.py
│   ├── test_security_report.py
│   ├── test_security_scanner.py
│   ├── test_typosquatting.py
│   ├── test_typosquatting_attack.py
│   └── test_vulnerability_checker.py
│
├── requirements.txt
├── requirements-dev.txt
├── run.py
├── README.md
└── .gitignore
```

*Note: This structure shows the main application files. Runtime files, virtual environments, and generated data are excluded.*

## ⚙️ Installation and Setup

Follow these steps to run SupplyGuard on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/Suhana-shaikh05/SupplyGuard.git
```

### 2. Navigate to the Project Directory

```bash
cd SupplyGuard
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

For development and testing dependencies:

```bash
pip install -r requirements-dev.txt
```

## ▶️ Running the Application

Start the Flask application using:

```bash
python run.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

Register a user account or log in to access the SupplyGuard dashboard and its security modules.

## 🧪 Testing

SupplyGuard uses Pytest for automated testing of its security services and application logic.

Run the complete test suite:

```bash
python -m pytest -v
```

### Test Results

- **Total automated tests:** 74
- **Passed:** 74
- **Failed:** 0
- **Test files:** 15

All 74 automated tests passed in the latest recorded test run.

### Areas Covered by Tests

- Attack simulation and defensive responses
- Dependency resolution
- Dependency parsing and vulnerability analysis
- Typosquatting detection
- Risk assessment
- SBOM generation and validation
- File integrity verification
- Security report generation

## 🔐 Security Analysis and Risk Assessment

SupplyGuard uses a project-defined risk scoring mechanism to classify dependency risks.

| Risk Score | Risk Level |
|---|---|
| 0–19 | Safe |
| 20–39 | Low |
| 40–69 | Medium |
| 70–100 | High |

The scanner considers factors such as known vulnerabilities, unresolved exact versions, scan failures, and suspicious package names.

The score is an educational risk indicator developed for this project. It is not an official CVSS score.

## ⚠️ Security Limitations

SupplyGuard is an educational demonstration platform. The following limitations should be considered:

- Vulnerability information depends on the availability and response of the OSV API.
- Vulnerability checks use exact pinned package versions.
- Dependency version resolution uses package information from PyPI.
- Attack scenarios are predefined simulations and do not perform real attacks.
- Simulated defensive actions do not actually install, delete, or quarantine packages on the user's computer.
- File integrity checking compares uploaded files using SHA-256; it does not continuously monitor a repository.
- SBOM validation checks the generated document's structure and CycloneDX compliance. A valid SBOM does not guarantee that its components are secure.
- Risk scores are project-defined and should not replace a professional security assessment.

## 🚀 Future Enhancements

Potential improvements for future versions include:

- Integration with additional vulnerability databases.
- Support for more dependency file formats.
- Continuous dependency monitoring.
- Automated security alerts.
- Enhanced SBOM analysis and visualization.
- More configurable attack simulation scenarios.
- Improved security report exports.
- Role-based access control.
- Deployment using a production-ready server and hardened configuration.

## 🎯 Project Objective

The main objective of SupplyGuard is to demonstrate how software supply chain security risks can be identified, analysed, and addressed through a unified web-based platform.

It combines dependency security analysis, controlled attack simulations, SBOM management, file integrity verification, and consolidated reporting to provide an educational understanding of software supply chain defence.

## 👩‍💻 Author

**Suhana Shaikh**

GitHub: [Suhana-shaikh05](https://github.com/Suhana-shaikh05)

## 🔗 Project Repository

[https://github.com/Suhana-shaikh05/SupplyGuard](https://github.com/Suhana-shaikh05/SupplyGuard)

---

**SupplyGuard – Secure Software. Protect Dependencies.** 🛡️
