from database.db import init_db, insert_risk
from enrichment.abuseipdb import lookup_ip
from risk_engine.abuse_risk_score import calculate_abuse_risk


def create_abuseipdb_risk(ip_address):

    init_db()

    intel = lookup_ip(ip_address)

    score, level = calculate_abuse_risk(intel)

    likelihood = 5 if intel["abuse_score"] >= 90 else 4
    impact = 4 if intel["is_tor"] else 3
    control_effectiveness = 1

    risk = {
        "risk_title": f"Malicious IP Reputation Detected: {intel['ip']}",

        "source": "AbuseIPDB Threat Intelligence",

        "description": (
            f"AbuseIPDB enrichment identified IP {intel['ip']} with "
            f"abuse confidence score {intel['abuse_score']}, "
            f"{intel['reports']} abuse reports, country {intel['country']}, "
            f"and TOR status set to {intel['is_tor']}. "
            f"This indicates elevated likelihood of malicious activity and requires investigation."
        ),

        "owner": "SOC Team",

        "likelihood": likelihood,
        "impact": impact,
        "control_effectiveness": control_effectiveness,

        "inherent_risk": likelihood * impact,
        "residual_risk": score,
        "risk_level": level,

        "mitre": "T1110 - Brute Force / T1078 - Valid Accounts",
        "iso27001": "A.8.16 - Monitoring Activities",
        "nist_csf": "DE.CM-1 - Networks are monitored to find potentially adverse events"
    }

    insert_risk(risk)

    print("AbuseIPDB risk inserted successfully.")
    print("IP:", intel["ip"])
    print("Risk Score:", score)
    print("Risk Level:", level)


if __name__ == "__main__":
    create_abuseipdb_risk("185.220.101.1")
