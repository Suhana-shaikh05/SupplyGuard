# SupplyGuard
### Software Supply Chain Security Analysis, Attack Simulation & Defence Platform

**Secure Software. Protect Dependencies. Strengthen Trust.**

SupplyGuard is a Python-based software supply chain security platform designed to analyse third-party dependencies, identify potential security risks, simulate common supply chain attacks, and provide security insights to help developers make informed decisions about their software dependencies.

The project brings dependency analysis, vulnerability detection, typosquatting identification, integrity checking, Software Bill of Materials (SBOM) generation, and attack simulation together in one application.

---

## 1. Project Overview

Modern software applications depend on external libraries and packages. Although these dependencies speed up development, they can also introduce security vulnerabilities, malicious packages, outdated components, and integrity-related risks.

SupplyGuard aims to address these challenges by providing a centralised platform for examining software dependencies and understanding potential supply chain threats.

Users can upload dependency files, analyse packages, review identified risks, simulate selected attack scenarios, and generate security reports through a web-based interface.

The project also includes a desktop application wrapper that provides access to the existing SupplyGuard interface through a standalone desktop window.

## 2. Problem Statement

Software supply chains are increasingly exposed to security threats because applications rely on third-party packages and external components.

Some common risks include:

- Outdated packages containing known vulnerabilities.
- Typosquatting and misleading package names.
- Dependency confusion attacks.
- Compromised or manipulated software updates.
- Package integrity issues.
- Lack of visibility into third-party dependencies.

SupplyGuard provides a practical environment to identify, analyse, and demonstrate these risks.

## 3. Project Objectives

The main objectives of SupplyGuard are:

- Analyse third-party software dependencies.
- Identify packages with known security vulnerabilities.
- Detect suspicious package names and potential typosquatting.
- Examine dependency integrity.
- Assess overall dependency risk.
- Generate and validate Software Bill of Materials (SBOM).
- Demonstrate common software supply chain attack scenarios.
- Present findings through an understandable dashboard and security reports.

## 4. Key Features

### Dependency Analysis
- Upload dependency files for analysis.
- Parse package names and version information.
- Resolve dependency information.
- Examine third-party package risks.

### Vulnerability Detection
- Check dependencies against available vulnerability information.
- Identify known security advisories.
- Display vulnerability identifiers and available remediation information.
- Highlight potentially vulnerable package versions.

### Typosquatting Detection
- Identify suspicious package names.
- Compare package names against known naming patterns.
- Highlight possible misspellings and misleading package names.

### Dependency Integrity Analysis
- Examine package integrity information.
- Identify potential integrity-related concerns.
- Support dependency trust assessment.

### Risk Assessment
- Calculate risk scores based on configured security indicators.
- Categorise assessed risk as Safe, Low, Medium, or High.
- Present reasons contributing to the calculated risk.

### Attack Simulation
SupplyGuard includes modules for demonstrating selected software supply chain attack scenarios:

- Typosquatting attacks.
- Dependency confusion.
- Compromised software updates.

These simulations help demonstrate how dependency-related threats can affect software projects.

### Attack Defence Analysis
- Analyse simulated attack scenarios.
- Present defensive insights.
- Explain potential security weaknesses.
- Support awareness of dependency protection practices.

### SBOM Management
- Generate Software Bill of Materials.
- Validate SBOM information.
- Improve visibility into software components and dependencies.

### Security Reports
- Present dependency analysis findings.
- Summarise identified security concerns.
- Provide risk-related information.
- Support security review and documentation.

### Desktop Application
SupplyGuard also includes a PySide6-based desktop wrapper that launches the Flask application in an integrated desktop window.

---

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Dependency Analysis | Python package metadata and packaging tools |
| Vulnerability Information | OSV vulnerability database |
| Desktop Interface | PySide6 |
| Desktop Web Rendering | Qt WebEngine |
| Application Packaging | PyInstaller |
| Testing Framework | Pytest |
| Version Control | Git and GitHub |

---

## 6. System Architecture

SupplyGuard follows a modular architecture that separates application routing, security analysis, attack simulation, and data management.

```mermaid
flowchart TD
    A[User] --> B[SupplyGuard Interface]
    B --> C[Flask Application]
    C --> D[Dependency Parser]
    D --> E[Dependency Analysis]
    E --> F[Vulnerability Checker]
    E --> G[Typosquatting Detector]
    E --> H[Integrity Checker]
    F --> I[Risk Analyzer]
    G --> I
    H --> I
    I --> J[Security Results]
    C --> K[Attack Simulator]
    K --> L[Attack Defence Analysis]
    C --> M[SBOM Generator and Validator]
    J --> N[Dashboard and Security Reports]
    L --> N
    M --> N
```

### Main Architectural Components

- **Presentation Layer:** Provides the user interface and dashboard.
- **Application Layer:** Handles requests and coordinates application operations.
- **Analysis Layer:** Performs dependency parsing, vulnerability checks, integrity analysis, and risk assessment.
- **Attack Simulation Layer:** Demonstrates selected software supply chain attack scenarios.
- **Reporting Layer:** Generates security summaries and SBOM-related outputs.
- **Data Layer:** Manages application data and database operations.

---

## 7. Project Directory Structure

```text
SupplyGuard/
â”‚
â”œâ”€â”€ app/
â”‚   â”œâ”€â”€ models/
â”‚   â”‚
â”‚   â”œâ”€â”€ routes/
â”‚   â”‚   â””â”€â”€ main.py
â”‚   â”‚
â”‚   â”œâ”€â”€ services/
â”‚   â”‚   â”œâ”€â”€ dependency_parser.py
â”‚   â”‚   â”œâ”€â”€ dependency_resolver.py
â”‚   â”‚   â”œâ”€â”€ integrity_checker.py
â”‚   â”‚   â”œâ”€â”€ risk_analyzer.py
â”‚   â”‚   â”œâ”€â”€ sbom_generator.py
â”‚   â”‚   â”œâ”€â”€ sbom_validator.py
â”‚   â”‚   â”œâ”€â”€ security_report.py
â”‚   â”‚   â”œâ”€â”€ security_scanner.py
â”‚   â”‚   â”œâ”€â”€ typosquatting_detector.py
â”‚   â”‚   â”œâ”€â”€ vulnerability_checker.py
â”‚   â”‚   â”‚
â”‚   â”‚   â””â”€â”€ attack_simulator/
â”‚   â”‚       â”œâ”€â”€ attack_defense.py
â”‚   â”‚       â”œâ”€â”€ attack_manager.py
â”‚   â”‚       â”œâ”€â”€ attack_risk_analyzer.py
â”‚   â”‚       â”œâ”€â”€ compromised_update.py
â”‚   â”‚       â”œâ”€â”€ dependency_confusion.py
â”‚   â”‚       â””â”€â”€ typosquatting_attack.py
â”‚   â”‚
â”‚   â”œâ”€â”€ static/
â”‚   â”‚   â”œâ”€â”€ icons/
â”‚   â”‚   â””â”€â”€ style.css
â”‚   â”‚
â”‚   â”œâ”€â”€ templates/
â”‚   â”‚
â”‚   â”œâ”€â”€ __init__.py
â”‚   â””â”€â”€ database.py
â”‚
â”œâ”€â”€ high_risk_test/
â”‚
â”œâ”€â”€ tests/
â”‚
â”œâ”€â”€ desktop_app.py
â”œâ”€â”€ SupplyGuard.spec
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ requirements-dev.txt
â”œâ”€â”€ requirements-desktop.txt
â”œâ”€â”€ run.py
â”œâ”€â”€ .gitignore
â”œâ”€â”€ .gitattributes
â””â”€â”€ README.md
```

*The structure above highlights the main application components. Supporting files and individual templates are omitted for readability.*

---

## 8. Installation and Setup

### Prerequisites

- Python 3.10 or later.
- pip package manager.
- Git.
- Internet connectivity for vulnerability information retrieval.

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

Activate the environment.

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

For development and testing:

```bash
pip install -r requirements-dev.txt
```

---

## 9. Running the Application

Start the SupplyGuard application using:

```bash
python run.py
```

Open the local application in your browser using the address displayed in the terminal.

The dashboard provides access to the available dependency analysis, attack simulation, SBOM, and reporting features.

---

## 10. How SupplyGuard Works

The general workflow of SupplyGuard is:

1. **Input:** The user uploads a supported dependency file.
2. **Parsing:** The application extracts package names and version information.
3. **Dependency Analysis:** Package information is processed for further examination.
4. **Vulnerability Checking:** Packages are checked against available vulnerability information.
5. **Typosquatting Analysis:** Suspicious package names are identified.
6. **Integrity Analysis:** Dependency integrity-related information is examined.
7. **Risk Assessment:** Security indicators are used to calculate risk scores.
8. **Result Presentation:** Findings are displayed through the dashboard.
9. **Reporting:** Security results can be reviewed through generated reports and SBOM functionality.

---

## 11. Risk Assessment Methodology

SupplyGuard uses a rule-based scoring approach to estimate dependency risk.

The current risk analyzer considers the following indicators:

| Security Indicator | Score Contribution |
|---|---:|
| Known vulnerable dependency | +75 |
| Missing exact dependency version | +20 |
| Vulnerability scan failure | +15 |
| Suspicious package name | +25 |

The total score is capped at 100.

### Risk Classification

| Risk Score | Risk Level |
|---|---|
| 0 | Safe |
| 1â€“49 | Low |
| 50â€“74 | Medium |
| 75â€“100 | High |

The score provides an indication of potential risk based on the configured rules. It should not be treated as a complete security guarantee or a replacement for professional security assessment.

---

## 12. Attack Simulation Modules

SupplyGuard includes an attack simulation component to demonstrate common dependency-related security threats.

### Typosquatting Attack
Demonstrates how attackers may exploit package-name similarities and user typing mistakes to introduce misleading dependencies.

### Dependency Confusion
Demonstrates risks associated with package resolution when public and private package names overlap.

### Compromised Update
Demonstrates how a manipulated or compromised software update could introduce unwanted changes into a dependency chain.

### Attack Defence
The defence analysis component examines simulated scenarios and presents information about potential risks and defensive measures.

**Note:** Attack simulations are intended for controlled educational and defensive testing. They are not intended to compromise real systems or third-party software.

---

## 13. Software Bill of Materials (SBOM)

A Software Bill of Materials provides an inventory of software components used within a project.

SupplyGuard includes SBOM generation and validation functionality to improve dependency visibility.

The SBOM functionality supports:

- Generating component inventory information.
- Reviewing software dependency details.
- Validating generated SBOM data.
- Supporting software component transparency.

---

## 14. Testing and Validation

SupplyGuard uses Pytest for automated testing.

The test suite covers important application components, including:

- Dependency parsing.
- Dependency resolution.
- Vulnerability checking.
- Risk analysis.
- Typosquatting detection.
- Integrity-related analysis.
- SBOM generation and validation.
- Security reporting.
- Attack simulation.
- Attack defence analysis.

### Run Tests

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Execute the complete test suite:

```bash
python -m pytest -v
```

### Latest Verified Test Result

```text
74 passed
0 failed
```

The test result reflects the latest verified local test run during project development. Test execution time may vary depending on the environment.

---

## 15. Security Considerations

- Vulnerability information depends on the availability and accuracy of external security data sources.
- A package without a detected vulnerability is not necessarily completely secure.
- Risk scores are based on configured rules and should be interpreted as assessment indicators.
- Dependency files should be reviewed before installing their packages.
- Uploaded files should be treated as untrusted input.
- Security simulations should be performed only in controlled environments.
- The application should be deployed with appropriate security configuration before production use.

---

## 16. Current Limitations

SupplyGuard is an academic and development project. Some limitations include:

- Vulnerability analysis depends on available external vulnerability information.
- Risk scores represent configured indicators rather than a complete security audit.
- Detection results may require manual verification.
- Attack simulations represent selected scenarios rather than every possible supply chain attack.
- Production deployment requires additional security hardening and operational testing.
- Desktop packaging configuration is included, but packaged distribution should be independently tested.

---

## 17. Future Enhancements

Potential improvements include:

- Additional vulnerability intelligence sources.
- Expanded package ecosystem support.
- Improved dependency graph visualisation.
- More advanced malicious package detection.
- Enhanced integrity verification.
- Additional attack simulation scenarios.
- Automated remediation recommendations.
- Improved SBOM standards and interoperability.
- Stronger authentication and access control.
- Expanded desktop application testing.

---

## 18. Contributing

Contributions and suggestions are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make the required changes.
4. Run the automated tests.
5. Submit a pull request with a clear description.

---

## 19. License

No open-source license has currently been specified for this repository.

Until a license is added, the project should not be assumed to be available for unrestricted reuse, modification, or redistribution.

---

## 20. Project Information

**Project Name:** SupplyGuard

**Project Domain:** Cybersecurity

**Project Area:** Software Supply Chain Security

**Primary Language:** Python

**Application Framework:** Flask

**Project Type:** Academic Major Project

**Repository:**
https://github.com/Suhana-shaikh05/SupplyGuard

---

**SupplyGuard â€” Secure Software. Protect Dependencies. Strengthen Trust.**
