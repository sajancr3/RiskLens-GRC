from ingestion.nikto_ingestor import parse_nikto_report

findings = parse_nikto_report(
    "data_sources/nikto_report.txt"
)

print("\n=== NIKTO FINDINGS ===\n")

for finding in findings:
    print(finding)