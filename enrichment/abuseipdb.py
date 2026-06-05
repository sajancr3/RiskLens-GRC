import requests
import os

ABUSEIPDB_API_KEY = os.getenv("ABUSEIPDB_API_KEY")

def lookup_ip(ip_address):

    url = "https://api.abuseipdb.com/api/v2/check"

    headers = {
        "Key": ABUSEIPDB_API_KEY,
        "Accept": "application/json"
    }

    params = {
        "ipAddress": ip_address,
        "maxAgeInDays": 90
    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    data = response.json()["data"]

    return {
        "ip": data["ipAddress"],
        "abuse_score": data["abuseConfidenceScore"],
        "reports": data["totalReports"],
        "country": data["countryCode"],
        "is_tor": data["isTor"]
    }