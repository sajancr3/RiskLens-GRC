# intake/ollama_classifier.py

import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

def classify_with_ollama(text):

    prompt = f"""
You are a GRC risk analyst.

Analyze the finding below.

Return ONLY valid JSON.

Finding:
{text}

Output format:

{{
    "finding_type":"",
    "category":"",
    "severity":"",
    "owner":"",
    "framework":""
}}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    return json.loads(result["response"])