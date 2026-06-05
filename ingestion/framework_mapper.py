import json

def load_framework_mappings():
    with open("data_sources/framework_mappings.json", "r") as f:
        return json.load(f)


def map_frameworks(risk_title):
    mappings = load_framework_mappings()

    for keyword, mapping in mappings.items():
        if keyword.lower() in risk_title.lower():
            return mapping

    return {
        "mitre": "N/A",
        "iso27001": "N/A",
        "nist_csf": "N/A"
    }