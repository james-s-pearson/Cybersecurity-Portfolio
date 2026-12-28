# Third-Party Security Posture Assessor

> **Status:** in progress.

A tool that assesses vendors' **public, passive** security signals (email
authentication, TLS certificates and protocols, HTTP security headers and a
vulnerability disclosure contact) and turns them into a **vendor risk report**:
a score and grade per vendor, a risk tier that combines the score with how
critical the vendor is, urgent flags, and the follow-up questions to send each
vendor.

## Why this project

Third-party risk management is a daily job at GRC teams and at security vendors
(security ratings platforms do a large-scale version of this). This project
shows:

- **Business framing:** the output is a decision document for a procurement or
  risk committee, not a pile of DNS records.
- **A defensible methodology:** the scoring is written down, weighted and
  versioned, and its limits are stated.
- **Timeliness:** public TLS certificate lifetimes are shrinking (200 days from
  March 2026, 100 days from March 2027, 47 days from March 2029, under the
  CA/Browser Forum's ballot SC-081). Certificate expiry monitoring is becoming a
  real operational risk, and this tool flags it.
- **Engineering discipline:** an offline mode with recorded answers makes the
  results reproducible and testable.

This connects to my customer success background: client-facing roles at
security vendors discuss vendor risk with customers every day.

## How this was made

This is an original project I drafted with AI, not a course exercise or a
tutorial. It is based on the work that third-party risk and GRC teams perform.
The sample data, the answer key, vendors and their recorded answers are all
made up. My AI assistant generated them, along with the expected results, so
that my tool can be checked against a known answer.

I am building it in stages, from reading the inputs to a live mode and a memo
for a risk committee. I personally write the code in Python, AI only supports
as a tutor and never writes the "My Code".

## Security+ connection

- **5.3 Third-party risk:** vendor assessment, questionnaires, vendor
  monitoring, due diligence.
- **4.5 Email security:** SPF, DKIM, DMARC.
- **1.4 Cryptographic solutions:** certificates, certificate authorities,
  expiry, trust.
- **3.2 Secure communication:** TLS versions.
- **2.2 Threat vectors:** supply chain, brand impersonation (weak DMARC enables
  spoofing).
- **5.1 Governance:** NIST CSF 2.0 supply chain subcategories (GV.SC).

## What it will do

- Read `data/vendors.csv`: vendor, domain, criticality, data shared.
- For each domain, collect the signals: SPF and DMARC records, the TLS
  certificate (trusted, issuer, days to expiry), the negotiated TLS version, the
  HSTS header, and whether a valid `/.well-known/security.txt` exists (RFC
  9116).
- Score each vendor with the methodology in `METHODOLOGY.md`, assign a grade and
  a risk tier, and raise urgent flags.
- Produce a Markdown vendor risk report with tailored follow-up questions.
- `--offline` mode reads `data/fixtures.json` instead of the network.

## Skills practiced

- DNS TXT lookups (`dig` via `subprocess`, or the `dnspython` library)
- `ssl` and `socket` to inspect certificates and TLS versions
- `urllib.request` for headers and `security.txt`
- Regular expressions for SPF and DMARC parsing
- Reviewing a scoring model and risk matrix against published standards
- `pytest` with fixtures, so tests never touch the network
- Report generation in Markdown

## Requirements

- Python 3.13, `pytest`
- Optional: `dnspython` (`pip install dnspython`), or use `dig`, which comes
  with macOS

## Safety and ethics

- **Passive and light only:** one DNS lookup per record, one HTTPS connection to
  port 443, one request for `security.txt`. No port scanning, no vulnerability
  probing, no login attempts.
- Live mode is for domains you are entitled to assess: your own, or vendors in a
  real or role-played procurement with permission. For the portfolio, publish
  only the offline fictional results.
- Ratings are not verdicts. Public signals are a narrow view, and a low score
  means "ask questions", not "insecure".

## Deliverables

- The tool, `METHODOLOGY.md` and tests.
- The vendor risk report for the six fictional vendors.
- A one-page memo: how I would use this in a vendor onboarding process, its
  limits, and how it maps to NIST CSF 2.0 GV.SC subcategories.

## Usage

_To be filled in when the program is finished._
