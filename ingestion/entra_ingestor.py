import pandas as pd
from database.db import init_db, insert_risk

def get_risk_level(score):
    if score <= 5:
        return "LOW"
    elif score <= 10:
        return "MEDIUM"
    elif score <= 15:
        return "HIGH"
    return "CRITICAL"


def create_risk(title, description, owner, likelihood, impact, control_effectiveness):
    inherent = likelihood * impact
    residual = max(inherent - control_effectiveness, 0)

    return {
        "risk_title": title,
        "source": "Microsoft Entra Dataset",
        "description": description,
        "owner": owner,
        "likelihood": likelihood,
        "impact": impact,
        "control_effectiveness": control_effectiveness,
        "inherent_risk": inherent,
        "residual_risk": residual,
        "risk_level": get_risk_level(residual)
    }


def ingest_entra_dataset():
    init_db()

    df = pd.read_csv("data_sources/entra_users.csv")

    users_without_mfa = df[df["mfa_enabled"] == "No"]
    privileged_without_mfa = users_without_mfa[
        users_without_mfa["role"].str.contains("Administrator|Privileged", case=False)
    ]
    dormant_accounts = df[df["last_login_days"] >= 90]
    guest_accounts = df[df["user_type"] == "Guest"]

    if len(users_without_mfa) > 0:
        insert_risk(create_risk(
            "Weak MFA Coverage",
            f"{len(users_without_mfa)} users do not have MFA enabled.",
            "IAM Team",
            4,
            4,
            6
        ))

    if len(privileged_without_mfa) > 0:
        insert_risk(create_risk(
            "Privileged Accounts Without MFA",
            f"{len(privileged_without_mfa)} privileged accounts do not have MFA enabled.",
            "Security Operations",
            5,
            5,
            5
        ))

    if len(dormant_accounts) > 0:
        insert_risk(create_risk(
            "Dormant Accounts Detected",
            f"{len(dormant_accounts)} accounts have not logged in for 90+ days.",
            "IAM Team",
            3,
            4,
            7
        ))

    if len(guest_accounts) > 0:
        insert_risk(create_risk(
            "Guest Account Exposure",
            f"{len(guest_accounts)} guest accounts exist in the tenant.",
            "IT Governance",
            3,
            3,
            5
        ))

    print("Entra dataset ingested successfully.")