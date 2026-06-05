import re

from database.db import insert_risk


def parse_nikto_report(file_path):

    findings = []

    with open(file_path, "r") as f:
        content = f.readlines()

    for line in content:

        if "X-Frame-Options" in line:
            findings.append(
                {
                    "risk_title": "Clickjacking Risk",
                    "risk_level": "MEDIUM",
                    "iso27001": "A.8.28 Secure Coding"
                }
            )

        elif "X-Content-Type-Options" in line:
            findings.append(
                {
                    "risk_title": "Content Type Spoofing Risk",
                    "risk_level": "MEDIUM",
                    "iso27001": "A.8.28 Secure Coding"
                }
            )

        elif "outdated" in line:
            findings.append(
                {
                    "risk_title": "Outdated Software Component",
                    "risk_level": "HIGH",
                    "iso27001": "A.8.8 Technical Vulnerability Management"
                }
            )

        elif "wp-config.php" in line:
            findings.append(
                {
                    "risk_title": "Sensitive Configuration Exposure",
                    "risk_level": "CRITICAL",
                    "iso27001": "A.8.12 Data Leakage Prevention"
                }
            )

    return findings


def import_nikto_risks(file_path):

    findings = parse_nikto_report(file_path)

    for finding in findings:

        risk = {
            "risk_title": finding["risk_title"],
            "source": "Nikto",

            "description":
            f"Nikto finding: {finding['risk_title']}",

            "owner": "Application Security",

            "likelihood": 3,
            "impact": 3,
            "control_effectiveness": 1,

            "inherent_risk": 9,
            "residual_risk": 8,

            "risk_level": finding["risk_level"],

            "mitre": "T1190",
            "iso27001": finding["iso27001"],
            "nist_csf": "PR.IP"
        }

        insert_risk(risk)