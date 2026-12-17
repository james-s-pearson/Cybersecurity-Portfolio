# Risk Register and KRI Report

> **Status:** finished

A command-line tool that reads a risk register, scores and ranks each risk,
flags overdue reviews, calculates key risk indicators (KRIs) and draws a chart
of the results.

**See the code:** [risk_register_report.py](risk_register_report.py#L27). I
wrote it one stage at a time, with an AI assistant as my tutor. The
[stages](#stages) below show how it was built.

## Why this project

Risk registers, risk scoring and KRI reporting are standard parts of GRC job
descriptions. A risk register is also a standard project-management tool, so
this connects my PMP experience with security risk.

For GRC vendor roles, risk registers are the core of what GRC platforms
manage for customers.

## Why not just use Excel?

For a register with 14 risks, I would. Excel can score the risks, flag late
reviews and draw the chart.

I wrote this as a program to practice Python on a process I already know from
project management. The register is the record: people decide what goes in it.
The program is the report: it works out the scores, the ranking and what is
overdue.

A script becomes the better choice when:

- the report has to run on a schedule, without anyone opening a file
- the data comes from several teams or systems
- the rules need to be tested and protected from accidental changes

This version does not do all of that yet. It is a small, working example of the
logic.

## How this was made

This is an original project, not a course exercise or a tutorial. It is based
on the work that GRC job postings ask for. An AI assistant drafted the first
objectives and stages, and I changed them as the project went on.

I built it in seven stages, from reading the register to writing automated
tests. I wrote the code in Python, with the assistant as my tutor.

The risk decisions are mine: what each score means, which risks need an owner
or a treatment plan, and how a KRI and its threshold show when to act. Some of
them came from disagreeing with the assistant, and [NOTES.md](NOTES.md)
explains why. The biggest change was redesigning the register around KRIs and
their thresholds.

The sample data is made up. The assistant generated it, and I had it corrected
where it did not fit my rules.

## Security+ connection

Topics this project builds, using the SY0-701 domain names:

- **Security Program Management and Oversight:** risk identification and
  assessment, risk registers, key risk indicators, risk owners, risk
  appetite, and risk treatment (accept, transfer, avoid, mitigate).

## What it does

- Read `risk_register_sample.csv`.
- Score each risk as likelihood x impact, and assign a band.
- Rank the risks from highest to lowest score.
- Flag risks whose review is overdue.
- Compare each risk's KRI with its threshold, and list the ones that need action
  now and the ones rising toward it.
- Summarize the register: the number of high and critical risks, the share with
  an overdue review, and risks with no owner.
- Draw a bar chart of the number of risks in each band.
- Report rows with invalid scores instead of crashing.

## Scoring rule for the sample

- Score = likelihood x impact, each a whole number from 1 to 5.
- Bands: 1-4 Low, 5-9 Medium, 10-16 High, 20-25 Critical.

This is a decision, not a law. I can change it later and record why in the
notes.

## What the scores mean

**Likelihood: how often could this happen?**

- **5, Almost certain:** more than once a year
- **4, Likely:** about once a year
- **3, Possible:** less than once a year, but at least once every 3 years
- **2, Unlikely:** less than once every 3 years, but at least once every 5
- **1, Rare:** less than once every 5 years

**Impact: how much harm would it do?** Use the highest level that any one of
these harms reaches.

- **5, Severe:** key operations down for more than a week; mass exposure or
  permanent loss of regulated data; very large losses or fines; lasting loss
  of public or customer trust
- **4, Major:** key operations down for 1 to 7 days; sensitive data exposed;
  large unplanned costs or formal action by a regulator; widespread negative
  attention
- **3, Moderate:** key operations disrupted for less than a day; limited
  exposure of internal data; costs that strain a budget, or a reportable
  issue; customer complaints or local attention
- **2, Minor:** brief, local slowdown; only non-sensitive data affected; small
  costs and no legal exposure; a few people notice
- **1, Negligible:** no noticeable effect on operations, data, costs,
  compliance or reputation

## KRIs and thresholds

Each risk in the register has a key risk indicator (KRI): something measurable
that shows whether the risk is becoming more likely or more harmful.

- **`kri`:** what is measured
- **`kri_previous` and `kri_current`:** the last two readings, which show
  whether it is rising or falling
- **`risk_threshold`:** the owner acts when the current reading reaches or goes
  above this number

The score has a different job. It shows how serious a risk is compared with the
others. When a KRI moves, the owner should review the likelihood and impact
scores too.

To keep the sample simple, each risk has one KRI, and a higher reading is always
worse. A real risk can have several KRIs.

## Risk treatment policy

Every risk needs a named owner. Any risk rated High or Critical also needs a
treatment plan. A lower-rated risk can be raised to this level when its score
misses something important, such as harm to reputation. A risk at this level can
be accepted only if the owner approves it and records the reason.

## Making it quantitative

This register uses ratings from 1 to 5. To make it quantitative, I would add
the cost of one incident and the expected number of incidents per year, then
multiply them to get the annualized loss expectancy (ALE).

## Skills practiced

- A scoring function and banding logic
- Sorting with `sorted(..., key=...)`
- Dates with `timedelta`
- Charts with `matplotlib`
- Validating numbers in a range
- Automated tests with `pytest`

## Requirements

- Python 3.13
- `matplotlib`
- `pytest` for the tests

## Usage

Run it from this folder:

```sh
python3 risk_register_report.py
```

It prints the ranked risks, the overdue reviews, the KRIs and any rows with bad
data, then opens the chart in a window. Close the window to end the program.

Part of the output:

```text
KRIs At Or Above Threshold:
R-04 - Critical patches more than 14 days late: 1 -> 3 (threshold 1) - Rising
R-01 - Staff who click in phishing tests (%): 4 -> 7 (threshold 5) - Rising
R-03 - Critical vendors with an overdue security review: 1 -> 1 (threshold 1) - Steady
R-07 - Storage buckets open to the public: 3 -> 2 (threshold 1) - Falling
R-10 - Critical tasks only one person can do: 4 -> 4 (threshold 2) - Steady

KRIs Rising Toward Threshold:
R-02 - Days since the last successful backup restore test: 30 -> 45 (threshold 90)
R-09 - Hours to notify in the latest breach drill: 48 -> 60 (threshold 72)

Register Summary:
High or Critical: 8 of 12
Overdue reviews: 4 of 12 (33%)
Risks with no owner: 1 (R-07)
```

To run the tests:

```sh
python3 -m pytest
```

## Sample data

`risk_register_sample.csv` has 14 made-up risks. Two have invalid scores, and
one has no owner.

`expected_output.txt` has the correct answers for a report date of
**2026-10-15**.

## Stages

- [x] 1. Read the register and print each risk.
- [x] 2. Validate likelihood and impact; report bad rows.
- [x] 3. Score, band and rank the risks.
- [x] 4. Flag overdue reviews.
- [x] 5. Compare the KRIs with their thresholds and summarize the register.
- [x] 6. Draw the chart of risks by band.
- [x] 7. Add `pytest` tests for scoring and banding.

**Done when:** the ranking, overdue list and KRIs match `expected_output.txt`,
and the chart can be read without explanation.

## Notes

See [NOTES.md](NOTES.md) for what went wrong and what I learned.
