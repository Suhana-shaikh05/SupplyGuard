# 🛡️ SupplyGuard

### Software Supply Chain Attack Simulator and Defence Platform

**Secure Software. Protect Dependencies.**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![CycloneDX](https://img.shields.io/badge/SBOM-CycloneDX%201.6-5A45FF)](https://cyclonedx.org/)
[![Tests](https://img.shields.io/badge/Tests-74%20Passed-success?logo=pytest&logoColor=white)](#testing)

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
    U[User] --> UI[SupplyGuard Web Interface]
    UI --> APP[Flask Application]

    APP --> AUTH[Authentication and Sessions]
    APP --> SCAN[Dependency Scanner]
    APP --> SIM[Attack Simulator]
    APP --> SBOM[SBOM Manager]
    APP --> HASH[File Integrity Checker]
    APP --> REPORT[Security Report]

    SCAN --> TYPO[Typosquatting Detection]
    SCAN --> OSV[OSV Vulnerability Lookup]
    SCAN --> RISK[Project-Defined Risk Analysis]

    SIM --> T1[Typosquatting Scenario]
    SIM --> T2[Dependency Confusion Scenario]
    SIM --> T3[Compromised Update Scenario]

    SBOM --> CY[CycloneDX 1.6]
    HASH --> SHA[SHA-256 Comparison]