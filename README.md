# 🛡️ SupplyGuard
### Software Supply Chain Attack Simulator & Defence Platform

**Secure Software. Protect Dependencies.**

SupplyGuard is a Python-based software supply chain security platform designed to identify dependency-related risks, simulate common supply chain attacks, and provide security insights through a centralized dashboard.

It helps developers understand dependency vulnerabilities, detect suspicious package names, validate software integrity, and generate Software Bills of Materials (SBOMs).

---

## 🚀 Key Features

### 🔍 Dependency Security Scanner
- Parse Python dependency files.
- Analyse package versions.
- Identify known vulnerabilities using the OSV API.
- Detect suspicious package names and potential typosquatting.
- Calculate package-level risk scores.

### ⚔️ Supply Chain Attack Simulator
- Typosquatting attack simulation.
- Dependency confusion simulation.
- Compromised package update simulation.
- Attack risk analysis.
- Defensive security evaluation.

### 📦 Software Bill of Materials (SBOM)
- Generate CycloneDX-compatible SBOM documents.
- Validate generated SBOM files.
- Provide package-level dependency information.

### 🔐 File Integrity Monitoring
- Generate SHA-256 file hashes.
- Verify file integrity.
- Identify unexpected file modifications.

### 📊 Security Dashboard
- Monitor total scans and analysed packages.
- Track high-, medium-, and low-risk findings.
- Visualize historical scan activity.
- Review recent security results.

### 📄 Security Reporting
- Generate structured security reports.
- Review vulnerability findings.
- Inspect risk scores and explanations.
- Support security assessment workflows.

### 👤 Authentication & User Management
- User registration and login.
- Protected application routes.
- Session-based authentication.

### 🌐 Progressive Web Application
- Responsive interface.
- Progressive Web App support.
- Installable application experience.

---

## 🏗️ System Architecture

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

## ⚖️ Risk Classification

SupplyGuard calculates risk scores using vulnerability assessment and suspicious package-name detection.

| Risk Level | Score | Description |
|---|---:|---|
| Low | 0–49 | Low-risk findings or no significant issues detected |
| Medium | 50–74 | Elevated risk requiring further investigation |
| High | 75–100 | Significant security concerns requiring attention |

**Note:** The backend internally classifies a score of `0` as `Safe`. The dashboard groups safe results with the Low category.

---

## 🛠️ Technology Stack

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

## 📁 Project Structure

```text
SupplyGuard/
│
├── app/
│   ├── routes/
│   ├── services/
│   │   ├── attack_simulator/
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
├── requirements.txt
├── requirements-dev.txt
├── run.py
├── start_supplyguard.bat
└── README.md
```

---

## ⚙️ Installation & Setup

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

## 🧪 Testing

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

## 📸 Application Screenshots

Add screenshots of the application in `docs/screenshots/` and update the image paths below.

### Security Dashboard

![SupplyGuard Security Dashboard](docs/screenshots/dashboard.png)

### Dependency Scanner

![SupplyGuard Dependency Scanner](docs/screenshots/scanner.png)

### Attack Simulator

![SupplyGuard Attack Simulator](docs/screenshots/attack-simulator.png)

---

## 🔒 Security Considerations

- Vulnerability results depend on available external security intelligence.
- Package-name similarity detection is an indicator, not proof of malicious activity.
- Risk scores are intended to support security review, not replace professional security audits.
- External API availability may affect scan results.
- Always review dependency changes before deploying software to production.

---

## 🎯 Future Enhancements

- GitHub Actions integration.
- Automated dependency monitoring.
- Enhanced vulnerability prioritization.
- Additional package ecosystem support.
- Advanced attack simulation scenarios.
- Improved SBOM analysis.
- Security notification and alerting.
- CI/CD pipeline security integration.

---

## 👩‍💻 Author

**Suhana Shaikh**

Software Development | Cybersecurity | Python

GitHub: [@Suhana-shaikh05](https://github.com/Suhana-shaikh05)

Project Repository: [SupplyGuard](https://github.com/Suhana-shaikh05/SupplyGuard)

---

## ⭐ Support

If you find SupplyGuard useful, consider giving the repository a ⭐ on GitHub.

**SupplyGuard — Secure Software. Protect Dependencies.**