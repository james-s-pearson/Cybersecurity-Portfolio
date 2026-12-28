#########################################################################
#               Third-Party Security Posture Assessor
#########################################################################
#
## Prompt
## Assess vendors' public, passive security signals (SPF, DMARC, TLS
## certificate and version, HSTS, security.txt), score them with the
## documented methodology, combine the score with vendor criticality into a
## risk tier, flag urgent problems, and write a vendor risk report with
## tailored follow-up questions. --offline uses recorded answers.
#
## Stages
## 0. Understand each signal (NOTES.md).
## 1. Read vendors.csv and fixtures.json.
## 2. Score SPF and DMARC.
## 3. Score TLS trust, expiry, version, HSTS and security.txt.
## 4. Total, grade, risk tier and flags.
## 5. Generate vendor_risk_report.md.
## 6. pytest tests with fixtures and edge cases.
## 7. Live collectors behind the same interface (passive, with timeouts).
## 8. The one-page memo for a risk committee.
#
## Compare stage 4 with answer_key/expected_offline_results.txt.
## Rules: passive and light only; publish only the fictional results.
#
#########################################################################
#                            My Code
#########################################################################
