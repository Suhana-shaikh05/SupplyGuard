# ðŸ›¡ï¸ SupplyGuard
### Software Supply Chain Attack Simulator & Defence Platform

**Secure Software. Protect Dependencies.**

SupplyGuard is a Python-based software supply chain security platform designed to identify dependency-related risks, simulate common supply chain attacks, and provide security insights through a centralized dashboard.

It helps developers understand dependency vulnerabilities, detect suspicious package names, validate software integrity, and generate Software Bills of Materials (SBOMs).

---

## ðŸš€ Key Features

### ðŸ” Dependency Security Scanner
- Parse Python dependency files.
- Analyse package versions.
- Identify known vulnerabilities using the OSV API.
- Detect suspicious package names and potential typosquatting.
- Calculate package-level risk scores.

### âš”ï¸ Supply Chain Attack Simulator
- Typosquatting attack simulation.
- Dependency confusion simulation.
- Compromised package update simulation.
- Attack risk analysis.
- Defensive security evaluation.

### ðŸ“¦ Software Bill of Materials (SBOM)
- Generate CycloneDX-compatible SBOM documents.
- Validate generated SBOM files.
- Provide package-level dependency information.

### ðŸ” File Integrity Monitoring
- Generate SHA-256 file hashes.
- Verify file integrity.
- Identify unexpected file modifications.

### ðŸ“Š Security Dashboard
- Monitor total scans and analysed packages.
- Track high-, medium-, and low-risk findings.
- Visualize historical scan activity.
- Review recent security results.

### ðŸ“„ Security Reporting
- Generate structured security reports.
- Review vulnerability findings.
- Inspect risk scores and explanations.
- Support security assessment workflows.

### ðŸ‘¤ Authentication & User Management
- User registration and login.
- Protected application routes.
- Session-based authentication.

### ðŸŒ Progressive Web Application
- Responsive interface.
- Progressive Web App support.
- Installable application experience.

---

## ðŸ—ï¸ System Architecture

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

## âš–ï¸ Risk Classification

SupplyGuard calculates risk scores using vulnerability assessment and suspicious package-name detection.

| Risk Level | Score | Description |
|---|---:|---|
| Low | 0â€“49 | Low-risk findings or no significant issues detected |
| Medium | 50â€“74 | Elevated risk requiring further investigation |
| High | 75â€“100 | Significant security concerns requiring attention |

**Note:** The backend internally classifies a score of `0` as `Safe`. The dashboard groups safe results with the Low category.

---

## ðŸ› ï¸ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Vulnerability Intelligence | OSV API |
| Package Information | PyPI JSON API |
| SBOM Standard | CycloneDX |
| Integrity Algorithm | SHA-256 |
| Testing | Pytest |
| Application Type | Progressive Web Application |

---

## ðŸ“ Project Structure

```text
SupplyGuard/
â”‚
â”œâ”€â”€ app/
â”‚   â”œâ”€â”€ routes/
â”‚   â”œâ”€â”€ services/
â”‚   â”‚   â”œâ”€â”€ attack_simulator/
â”‚   â”‚   â”œâ”€â”€ dependency_parser.py
â”‚   â”‚   â”œâ”€â”€ dependency_resolver.py
â”‚   â”‚   â”œâ”€â”€ integrity_checker.py
â”‚   â”‚   â”œâ”€â”€ risk_analyzer.py
â”‚   â”‚   â”œâ”€â”€ sbom_generator.py
â”‚   â”‚   â”œâ”€â”€ sbom_validator.py
â”‚   â”‚   â”œâ”€â”€ security_report.py
â”‚   â”‚   â”œâ”€â”€ security_scanner.py
â”‚   â”‚   â”œâ”€â”€ typosquatting_detector.py
â”‚   â”‚   â””â”€â”€ vulnerability_checker.py
â”‚   â”‚
â”‚   â”œâ”€â”€ static/
â”‚   â””â”€â”€ templates/
â”‚
â”œâ”€â”€ instance/
â”œâ”€â”€ tests/
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ requirements-dev.txt
â”œâ”€â”€ run.py
â”œâ”€â”€ start_supplyguard.bat
â””â”€â”€ README.md
```

---

## âš™ï¸ Installation & Setup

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

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

For development and testing dependencies:

```bash
pip install -r requirements-dev.txt
```

### 6. Run the Application

```bash
python run.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

## ðŸ§ª Testing

SupplyGuard uses Pytest for automated testing.

Run the test suite:

```bash
python -m pytest -v
```

Run tests with a summary:

```bash
python -m pytest -q
```

Update the test count in this README using the results from your latest test run.

---

## ðŸ“¸ Application Screenshots

Add screenshots of the application in `docs/screenshots/` and update the image paths below.

### Security Dashboard

![SupplyGuard Security Dashboard](docs/screenshots/dashboard.png)

### Dependency Scanner

![SupplyGuard Dependency Scanner](docs/screenshots/scanner.png)

### Attack Simulator

![SupplyGuard Attack Simulator](docs/screenshots/attack-simulator.png)

---

## ðŸ”’ Security Considerations

- Vulnerability results depend on available external security intelligence.
- Package-name similarity detection is an indicator, not proof of malicious activity.
- Risk scores are intended to support security review, not replace professional security audits.
- External API availability may affect scan results.
- Always review dependency changes before deploying software to production.

---

## ðŸŽ¯ Future Enhancements

- GitHub Actions integration.
- Automated dependency monitoring.
- Enhanced vulnerability prioritization.
- Additional package ecosystem support.
- Advanced attack simulation scenarios.
- Improved SBOM analysis.
- Security notification and alerting.
- CI/CD pipeline security integration.

---

## ðŸ‘©â€ðŸ’» Author

**Suhana Shaikh**

Software Development | Cybersecurity | Python

GitHub: [@Suhana-shaikh05](https://github.com/Suhana-shaikh05)

Project Repository: [SupplyGuard](https://github.com/Suhana-shaikh05/SupplyGuard)

---

## â­ Support

If you find SupplyGuard useful, consider giving the repository a â­ on GitHub.

**SupplyGuard â€” Secure Software. Protect Dependencies.**