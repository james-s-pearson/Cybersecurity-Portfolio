# Notes: Third-Party Security Posture Assessor

## Stage 0: the signals in my own words

None yet.

## Problem / What went wrong

None yet.

## Methodology decisions

- December 27, 2026: reviewed version 1 against published standards (listed in
  METHODOLOGY.md under Sources) before starting, and adopted it with one
  change: security.txt counts only if it contains the `Contact` and `Expires`
  fields that RFC 9116 requires. The expected results are unchanged.

## Test results

None yet.

## What I learned

None yet.

## Questions I answered along the way

Still to answer, as I build:

1. Why can a vendor with a perfect score still be high risk?
2. What does `p=none` actually do, and why is it a common starting point?
3. How do 47-day certificates change certificate management for a company with
   500 domains?
4. What would you tell a vendor who is upset about their grade?

### Why does the tool use recorded answers instead of real domains?

My code uses recorded answers so that I can test it against verifiable data.
Live data changes, which makes checking my results unreliable. This project is
also shared publicly, and publishing security scores for real companies would be
irresponsible.
