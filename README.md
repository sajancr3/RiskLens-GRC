# RiskLens-GRC

## Threat-Informed Governance, Risk & Compliance Platform

RiskLens-GRC is a threat-informed Governance, Risk & Compliance platform that transforms technical security findings into structured business risk records.

The platform ingests findings from vulnerability intelligence, web security assessments, identity data, and threat intelligence sources. It enriches findings with real-world threat intelligence, applies deterministic risk scoring, maps risks to compliance frameworks, and stores governance-ready records in a risk register.

---

## Problem Statement

Security findings often come from disconnected sources such as scanners, threat intelligence feeds, audit notes, and security monitoring tools.

Without proper structure, these findings are difficult to prioritize, assign, track, and align with governance frameworks.

RiskLens solves this by converting technical findings into business-aligned risk records that support:

- Risk assessment
- Remediation tracking
- Compliance mapping
- Audit preparation
- Security governance reporting

---

## Key Features

### Threat Intelligence Enrichment

RiskLens integrates AbuseIPDB threat intelligence to enrich IP-based findings with:

- Abuse confidence score
- Historical abuse report count
- TOR exit node detection
- Country information

### Security Finding Ingestion

Current ingestion sources include:

- CISA Known Exploited Vulnerabilities
- Nikto web security findings
- Entra ID identity data
- Custom/unstructured security findings

### Deterministic Risk Scoring

RiskLens uses repeatable scoring logic based on:

- Threat reputation
- Abuse confidence
- Report volume
- TOR status
- Likelihood
- Impact
- Control effectiveness

### Compliance Mapping

Findings are mapped to governance and cybersecurity frameworks:

- ISO 27001
- NIST Cybersecurity Framework
- MITRE ATT&CK

### Risk Register Management

RiskLens automatically creates structured risk records containing:

- Risk title
- Description
- Source
- Risk owner
- Likelihood
- Impact
- Inherent risk
- Residual risk
- Risk level
- Framework mappings

---

## Architecture

```text
Security Findings
      |
      |-- CISA KEV
      |-- Nikto
      |-- Entra ID
      |-- AbuseIPDB
      |-- Custom Findings
      |
      v
Universal Intake / Ingestion Layer
      |
      v
Threat Intelligence Enrichment
      |
      v
Risk Scoring Engine
      |
      v
Compliance Mapping
      |
      v
SQLite Risk Register
