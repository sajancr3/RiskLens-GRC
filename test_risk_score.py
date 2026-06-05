from enrichment.abuseipdb import lookup_ip
from risk_engine.abuse_risk_score import calculate_abuse_risk

intel = lookup_ip("185.220.101.1")

score, level = calculate_abuse_risk(intel)

print("Threat Intel:")
print(intel)

print("\nRisk Score:", score)
print("Risk Level:", level)
