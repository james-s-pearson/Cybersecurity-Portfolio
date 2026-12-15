# Risk Register and KRI Report

> **Status:** in progress

A command-line tool that reads a risk register, scores and ranks each risk,
flags overdue reviews, calculates key risk indicators (KRIs) and draws a chart
of the results.

## Why this project

Risk registers, risk scoring and KRI reporting are standard parts of GRC job
descriptions. A risk register is also a standard project-management tool, so
this connects my PMP experience with security risk.

For GRC vendor roles, risk registers are the core of what GRC platforms
manage for customers.

## How this was made

## Security+ connection

Topics this project builds, using the SY0-701 domain names:

- **Security Program Management and Oversight:** risk identification and
  assessment, risk registers, key risk indicators, risk owners, risk
  appetite, and risk treatment (accept, transfer, avoid, mitigate).

## What it will do

- Read `risk_register_sample.csv`.
- Score each risk as likelihood x impact, and assign a band.
- Rank the risks from highest to lowest score.
- Flag risks whose review is overdue.
- Report KRIs: the number of high and critical risks, the share with an
  overdue review, and risks with no owner.
- Draw a bar chart of the number of risks in each band.
- Report rows with invalid scores instead of crashing.

## Scoring rule for the sample

- Score = likelihood x impact, each a whole number from 1 to 5.
- Bands: 1-4 Low, 5-9 Medium, 10-16 High, 20-25 Critical.

This is a decision, not a law. I can change it later and record why in the
notes.

## Skills practiced

- A scoring function and banding logic
- Sorting with `sorted(..., key=...)`
- Dates with `timedelta`
- Charts with `matplotlib`
- Validating numbers in a range
- `pytest`

## Requirements

- Python 3.13
- `matplotlib`
- `pytest` for the tests

## Usage

None yet. The planned command:

```sh
python3 risk_register_report.py risk_register_sample.csv
```

## Sample data

`risk_register_sample.csv` has 14 made-up risks. Two have invalid scores, and
one has no owner.

`expected_output.txt` has the correct answers for a report date of
**2026-10-15**. Work them out by hand first.

## Stages

- [ ] 1. Read the register and print each risk.
- [ ] 2. Validate likelihood and impact; report bad rows.
- [ ] 3. Score, band and rank the risks.
- [ ] 4. Flag overdue reviews.
- [ ] 5. Calculate the KRIs.
- [ ] 6. Draw the chart of risks by band.
- [ ] 7. Add `pytest` tests for scoring and banding.

**Done when:** the ranking, overdue list and KRIs match `expected_output.txt`,
and the chart can be read without explanation.

## Notes

See [NOTES.md](NOTES.md) for what went wrong and what I learned.
