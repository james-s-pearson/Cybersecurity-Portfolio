# Scoring methodology, version 1

Version 1 was drafted with AI and checked against the published standards
listed under Sources.

The expected results in `answer_key/` use exactly this version. If I change
it, I record the change and the reason, raise the version number, and produce
new results.

## Signals and points (100 in total)

- **SPF (15):** `-all` 15, `~all` 10, `?all` 3, no `all` mechanism 3, `+all` 0,
  missing 0, more than one SPF record 0 (invalid).
- **DMARC (25):** `p=reject` 25, `p=quarantine` 18, `p=none` 5, missing or
  invalid 0. Read the record at `_dmarc.<domain>`.
- **TLS trusted (20):** 20 if the certificate chain is trusted and not expired,
  otherwise 0.
- **Certificate expiry (10):** more than 30 days 10, 14 to 30 days 5, under 14
  days 0. Untrusted or expired: 0.
- **TLS version (10):** TLS 1.3 10, TLS 1.2 7, anything older 0.
- **HSTS (10):** `Strict-Transport-Security` header present 10, otherwise 0.
- **security.txt (10):** 10 if `/.well-known/security.txt` is present and
  contains the `Contact` and `Expires` fields that RFC 9116 requires,
  otherwise 0. The offline fixtures record only present or absent.

Days to expiry are calculated from the report date (`2026-10-15` in the
fixtures) to the certificate's expiry date.

## Grade

- A: 90 to 100
- B: 75 to 89
- C: 60 to 74
- D: 40 to 59
- F: below 40

## Risk tier (grade combined with criticality)

- **High criticality:** A Low, B Medium, C High, D Critical, F Critical.
- **Medium criticality:** A Low, B Low, C Medium, D High, F High.
- **Low criticality:** A, B and C Low; D and F Medium.

## Urgent flags (reported separately from the score)

- Certificate expired, or expiring in under 14 days.
- Certificate not trusted.
- TLS version older than 1.2.
- SPF `+all` (anyone may send as the domain).

Flags exist because a total score can hide an urgent problem. A vendor can score
an A and still have a certificate that expires next week.

## Known limits

- Public signals show hygiene, not overall security.
- DKIM cannot be checked without knowing the vendor's selector, so it is not
  scored.
- Weights are judgment calls, and a risk committee might change them.
- Certificate lifetimes are shrinking to 47 days from March 2029. Healthy
  certificates will then often have fewer than 30 days left, so the expiry
  lines need revisiting before then.

## Sources

Each scoring level was checked against these sources on December 27, 2026.

- **[CISA Binding Operational Directive 18-01](https://www.cisa.gov/binding-operational-directive-18-01),
  "Enhance Email and Web Security" (October 16, 2017).** Federal agencies had
  to publish SPF and DMARC records, starting at `p=none`, which it calls "a
  temporary policy setting", and reaching `p=reject`. Websites had to be
  "HTTPS-only, with HSTS." Supports the DMARC levels and the HSTS check. Cited
  as a federal benchmark.
- **[RFC 7208](https://www.rfc-editor.org/rfc/rfc7208), SPF (April 2014).**
  More than one SPF record is a permanent error. With no `all` mechanism, the
  result is neutral, the same as `?all`. Supports the SPF levels.
- **[NIST SP 800-52 Rev. 2](https://doi.org/10.6028/NIST.SP.800-52r2)
  (August 2019), section 3.1.** Servers use TLS 1.2 and should use TLS 1.3,
  and agencies had to support TLS 1.3 by January 1, 2024. Older versions are
  not allowed or are discouraged. On
  [November 19, 2026](https://www.nist.gov/news-events/news/2026/11/nist-revise-sp-800-52-rev-2-guidelines-selection-configuration-and-use),
  NIST announced that its revision will generally not allow TLS 1.0 or 1.1.
  Supports the TLS version levels and the flag for versions older than 1.2.
- **[Qualys SSL Labs, SSL Server Rating Guide](https://github.com/ssllabs/research/wiki/SSL-Server-Rating-Guide)
  (version 2009r, May 16, 2025).** An expired or untrusted certificate results
  in a zero score. TLS 1.0 or 1.1 caps the grade at B, no TLS 1.3 caps it at
  A-, and missing HSTS sets it to A-. Supports the trust, version and HSTS
  checks.
- **[RFC 9116](https://www.rfc-editor.org/rfc/rfc9116), security.txt (April
  2022).** The file must contain the `Contact` and `Expires` fields. Supports
  the security.txt check.
- **[CISA Binding Operational Directive 20-01](https://www.cisa.gov/binding-operational-directive-20-01)
  (September 2, 2020).** Federal agencies must publish a vulnerability
  disclosure policy and a security contact. Supports the value of a published
  disclosure contact.
- **[CA/Browser Forum ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)
  (voted April 2025).** Maximum public certificate lifetimes: 200 days from
  March 15, 2026, 100 days from March 15, 2027, and 47 days from March 15,
  2029. The basis for the expiry limit above.

**Not from a published standard:** the weights between signals, the 14-day and
30-day expiry lines, the grade bands and the risk tiers. These are judgment
calls. Commercial rating services do not publish a standard set of weights.
