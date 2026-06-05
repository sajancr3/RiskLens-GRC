from intake.ollama_classifier import classify_with_ollama


def normalize_input(raw_text):

    try:
        return classify_with_ollama(raw_text)

    except Exception:

        finding = {
            "source": "fallback_rule_engine",
            "finding_type": "Unknown",
            "category": "General Risk",
            "severity": "MEDIUM",
            "raw_input": raw_text
        }

        text = raw_text.lower()

        if "mfa" in text:
            finding["finding_type"] = "Weak MFA Coverage"
            finding["category"] = "Identity Security"
            finding["severity"] = "HIGH"

        elif "contractor" in text:
            finding["finding_type"] = "Dormant Access Risk"
            finding["category"] = "Identity Management"
            finding["severity"] = "HIGH"

        elif "vulnerability" in text:
            finding["finding_type"] = "Vulnerability Exposure"
            finding["category"] = "Vulnerability Management"
            finding["severity"] = "HIGH"

        elif "phishing" in text:
            finding["finding_type"] = "Phishing Risk"
            finding["category"] = "Security Awareness"
            finding["severity"] = "MEDIUM"

        return finding