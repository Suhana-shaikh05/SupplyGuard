# SupplyGuard

### Software Supply Chain Security Analysis, Attack Simulation & Defence Platform

**Secure Software. Protect Dependencies. Strengthen Trust.**

<p align="center">
  <strong>Identify Risks | Simulate Attacks | Analyse Dependencies | Strengthen Software Security</strong>
</p>

---

## Project Overview

**SupplyGuard** is a Python-based software supply chain security platform developed to analyse third-party dependencies, identify potential security weaknesses, simulate common supply chain attack scenarios, and provide actionable security insights.

Modern software applications rely heavily on open-source packages and external dependencies. These components can introduce vulnerabilities, malicious package risks, dependency confusion, and software integrity concerns.

SupplyGuard addresses these challenges through an integrated security assessment environment combining dependency vulnerability analysis, package-name similarity detection, attack simulation, software integrity verification, SBOM generation, and centralized security reporting.

The platform is designed to support developers and security learners in understanding, identifying, and evaluating software supply chain risks.

---

## Core Capabilities

### 01. Dependency Security Analysis

Analyse Python dependency files and evaluate package-level security risks.

- Dependency file parsing and package identification.
- Package version analysis.
- Vulnerability detection using the OSV API.
- Package information retrieval through PyPI.
- Potential typosquatting identification.
- Package-level risk scoring.
- Security findings and assessment results.

### 02. Supply Chain Attack Simulation

Explore common software supply chain attack scenarios in a controlled simulation environment.

| Attack Scenario | Security Objective |
|---|---|
| Typosquatting | Identify suspicious package-name similarities |
| Dependency Confusion | Demonstrate dependency resolution risks |
| Compromised Package Update | Evaluate risks associated with compromised updates |

Additional capabilities include attack risk analysis and defensive security evaluation.

### 03. Software Bill of Materials (SBOM)

Generate and validate software component information.

- CycloneDX-compatible SBOM generation.
- Dependency component representation.
- SBOM validation.
- Improved software component visibility.
- Support for software supply chain transparency.

### 04. File Integrity Verification

Evaluate file integrity using cryptographic hashing.

- SHA-256 hash generation.
- File integrity verification.
- Modification detection.
- Integrity assessment results.

### 05. Centralized Security Dashboard

Monitor security activity through a unified dashboard.

- Total recorded scans.
- Packages analysed across scan history.
- High-, medium-, and low-risk findings.
- Historical scan risk trends.
- Recent security assessment activity.

### 06. Security Reporting

Present security assessment results in a structured format.

- Vulnerability findings.
- Package-level risk information.
- Risk explanations.
- Security assessment reporting.

### 07. Application Security & Accessibility

- User registration and authentication.
- Session-based access control.
- Responsive web interface.
- Progressive Web Application support.

---

## System Architecture

SupplyGuard follows a modular application architecture that separates web application functionality, security analysis services, attack simulation, and data persistence.

```mermaid
flowchart TB
    A[User] --> B[Web Interface]
    B --> C[Flask Application]

    C --> D[Dependency Analysis]
    C --> E[Attack Simulation]
    C --> F[SBOM Management]
    C --> G[File Integrity]

    D --> H[Vulnerability Checker]
    D --> I[Typosquatting Detector]

    H --> J[Risk Analyzer]
    I --> J

    H <--> K[OSV API]
    D <--> L[PyPI API]

    E --> M[Attack Risk Analysis]
    F --> N[SBOM Generation and Validation]
    G --> O[SHA-256 Verification]

    J --> P[Security Results]
    M --> P
    N --> P
    O --> P

    P --> Q[Security Dashboard and Reports]
    Q --> R[(SQLite Database)]
```

---

## Risk Assessment Model

SupplyGuard evaluates dependency risk using vulnerability findings and suspicious package-name indicators.

| Risk Classification | Score | Interpretation |
|---|---:|---|
| Low | 0–49 | Low-risk assessment results |
| Medium | 50–74 | Elevated risk requiring investigation |
| High | 75–100 | Significant security concerns |

**Scoring note:** The backend internally identifies a score of zero as `Safe`. The dashboard groups safe results with the Low category.

Risk scores are intended to support security assessment and should not be interpreted as a guarantee that a package is safe or malicious.

---

## Technology Stack

| Layer | Technology |
|---|---|
| Language | Python |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite |
| Vulnerability Intelligence | OSV API |
| Package Metadata | PyPI JSON API |
| SBOM | CycloneDX |
| File Integrity | SHA-256 |
| Automated Testing | Pytest |
| Application Architecture | Modular Flask Application |
| Web Experience | Progressive Web Application |

---

## Project Architecture

```text
SupplyGuard/
│
├── app/
│   ├── routes/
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
│   └── templates/
│
├── instance/
├── tests/
│
├── requirements.txt
├── requirements-dev.txt
├── run.py
├── start_supplyguard.bat
└── README.md
```

---

## Installation & Configuration

### Prerequisites

- Python 3.12 or later
- Git
- pip
- Modern web browser

### 1. Clone the Repository

```bash
git clone https://github.com/Suhana-shaikh05/SupplyGuard.git
```

### 2. Navigate to the Project

```bash
cd SupplyGuard
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Project Dependencies

```bash
pip install -r requirements.txt
```

For development and testing:

```bash
pip install -r requirements-dev.txt
```

---

## Application Execution

Start the application:

```bash
python run.py
```

Access the local application:

```text
http://127.0.0.1:5000
```

---

## Quality Assurance & Testing

SupplyGuard uses Pytest to execute automated tests for application functionality and security analysis services.

Run the complete test suite:

```bash
python -m pytest -v
```

Run tests with a concise summary:

```bash
python -m pytest -q
```

---

## Application Preview

The following sections are intended for actual application screenshots.

### Security Operations Dashboard

Overview of recorded scans, dependency analysis, and security risk trends.

![Security Dashboard](docs/screenshots/dashboard.png)

### Dependency Security Scanner

Dependency vulnerability analysis and package-level security assessment.

![Dependency Scanner](docs/screenshots/scanner.png)

### Attack Simulation Environment

Controlled simulation of software supply chain attack scenarios.

![Attack Simulator](docs/screenshots/attack-simulator.png)

---

## Security Scope & Limitations

SupplyGuard is a security analysis and educational platform. Its results depend on the available package metadata, vulnerability intelligence, and implemented detection mechanisms.

- Vulnerability detection depends on external security intelligence sources.
- Package-name similarity is an indicator and does not establish malicious intent.
- Risk scoring is based on implemented assessment rules.
- External API failures can affect scan completeness.
- File integrity verification depends on trustworthy reference hashes.
- Simulation results do not represent actual attacks against external package registries.

Security findings should be reviewed before making production deployment decisions.

---

## Development Roadmap

Potential areas for continued development include:

- GitHub Actions and CI/CD integration.
- Automated dependency monitoring.
- Expanded package ecosystem support.
- Enhanced vulnerability prioritization.
- Additional supply chain attack scenarios.
- Advanced SBOM analysis.
- Security alerts and notifications.
- Extended dependency intelligence.
- Improved security assessment reporting.

---

## Project Information

| Attribute | Details |
|---|---|
| Project | SupplyGuard |
| Category | Software Supply Chain Security |
| Application | Web-Based Security Platform |
| Backend | Python / Flask |
| Database | SQLite |
| SBOM Standard | CycloneDX |
| Repository | GitHub |

---

## Author

**Suhana Shaikh**

Software Development | Python | Cybersecurity

- GitHub Profile: [Suhana-shaikh05](https://github.com/Suhana-shaikh05)
- Project Repository: [SupplyGuard](https://github.com/Suhana-shaikh05/SupplyGuard)

---

## Support & Contributions

If you find this project useful, consider starring the repository.

Suggestions, improvements, and contributions that strengthen software supply chain security are welcome.

---

<p align="center">
  <strong>SupplyGuard</strong><br/>
  Secure Software. Protect Dependencies. Strengthen Trust.
</p>