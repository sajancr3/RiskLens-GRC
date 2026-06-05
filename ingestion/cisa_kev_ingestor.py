import json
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


def calculate_likelihood(internet_facing, known_ransomware):

    score = 3

    if internet_facing == "Yes":
        score += 1

    if known_ransomware == "Known":
        score += 1

    return min(score, 5)


def calculate_impact(criticality):

    if criticality == "Critical":
        return 5

    elif criticality == "High":
        return 4

    elif criticality == "Medium":
        return 3

    return 2


def calculate_control_effectiveness(patch_status):

    if patch_status == "Patched":
        return 15

    return 3


def create_risk(asset, kev_item):

    likelihood = calculate_likelihood(
        asset["internet_facing"],
        kev_item.get("knownRansomwareCampaignUse", "Unknown")
    )

    impact = calculate_impact(
        asset["criticality"]
    )

    control_effectiveness = calculate_control_effectiveness(
        asset["patch_status"]
    )

    inherent = likelihood * impact

    residual = max(
        inherent - control_effectiveness,
        0
    )

    return {

        "risk_title":
        f"Known Exploited Vulnerability Exposure: {kev_item.get('cveID')}",

        "source":
        "CISA KEV Catalog",

        "description":
        (
            f"{asset['asset_name']} uses "
            f"{asset['vendor']} {asset['product']} and may be exposed to "
            f"{kev_item.get('vulnerabilityName')}. "
            f"Required action: {kev_item.get('requiredAction')}"
        ),

        "owner":
        asset["business_unit"],

        "likelihood":
        likelihood,

        "impact":
        impact,

        "control_effectiveness":
        control_effectiveness,

        "inherent_risk":
        inherent,

        "residual_risk":
        residual,

        "risk_level":
        get_risk_level(residual),

        "mitre":
        "T1190 - Exploit Public-Facing Application",

        "iso27001":
        "A.8.8 - Management of Technical Vulnerabilities",

        "nist_csf":
        "ID.RA-1 - Vulnerabilities are identified and documented"
    }


def ingest_cisa_kev():

    init_db()

    assets = pd.read_csv(
        "data_sources/assets.csv"
    )

    with open(
        "data_sources/cisa_kev_sample.json",
        "r"
    ) as f:

        kev_data = json.load(f)

    vulnerabilities = kev_data.get(
        "vulnerabilities",
        []
    )

    created = 0

    for _, asset in assets.iterrows():

        asset_vendor = str(
            asset["vendor"]
        ).lower()

        asset_product = str(
            asset["product"]
        ).lower()

        for item in vulnerabilities:

            vendor = str(
                item.get("vendorProject", "")
            ).lower()

            product = str(
                item.get("product", "")
            ).lower()

            vendor_match = (
                asset_vendor in vendor
                or vendor in asset_vendor
            )

            product_match = (
                asset_product in product
                or product in asset_product
            )

            if (
                vendor_match
                and product_match
                and asset["patch_status"] == "Unpatched"
            ):

                risk = create_risk(
                    asset,
                    item
                )

                insert_risk(risk)

                created += 1

    print(
        f"CISA KEV ingestion completed. Risks created: {created}"
    )