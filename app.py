from risk_engine.risk_calculator import calculate_risks

risks = calculate_risks()

print("\n=== RISKLENS GRC ===\n")

for risk in risks:

    print(
        f"""
Risk ID: {risk['risk_id']}
Title: {risk['title']}
Owner: {risk['owner']}

Inherent Risk: {risk['inherent_risk']}
Residual Risk: {risk['residual_risk']}

Risk Level: {risk['risk_level']}
"""
    )