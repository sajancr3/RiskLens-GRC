from ingestion.nikto_ingestor import import_nikto_risks

import_nikto_risks(
    "data_sources/nikto_report.txt"
)

print("Nikto findings imported successfully.")