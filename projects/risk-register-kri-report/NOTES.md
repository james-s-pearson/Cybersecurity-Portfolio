# Notes: Risk Register and KRI Report

## Problem / What went wrong

- My first check for valid scores accepted 0, and returned nothing at all for
  numbers that were out of range.
- I tried to loop over the CSV reader after the file had closed, which crashed
  the program.
- The overdue list would not sort. My function named its input `date` but used
  `risk`, so it read the same leftover risk every time. There was no error.
- The overdue count came out as 12 of 12, because I checked a value left over
  from an earlier loop. My next try counted the reviews that were on time.
- I collected the blank owner instead of the risk ID. The count was still right,
  which hid the mistake.
- I compared KRI readings as text, so a change from 9 to 12 would have shown as
  falling.
- A KRI sitting exactly on its threshold was missing from both KRI lists. When I
  fixed that, the thresholds of 0 in the sample data raised false alarms, so
  they became 1.
- My score function only worked inside the report, because it used a variable
  from the loop instead of its own inputs. A test caught it.

## What I learned

- **Values from a CSV are text.** They need `int()` before any math or
  comparison, and each value needs its own.
- **Variables outlive their loop.** A value left over from an earlier loop gives
  a wrong answer without an error. Anything that belongs to one risk should be
  saved on that risk.
- **A function should use only what it is given.** Then it works in the report,
  in a test, or anywhere else.
- **A right total can hide a wrong list.** Check what was counted, not only how
  many.
- **Boundaries need a decision.** `>` or `>=` decides whether a risk that
  reaches its threshold gets treated.
- **A failed test does not always mean the code is wrong.** I expected a score
  of 19 to be High, but two numbers from 1 to 5 can never make 19. The test was
  wrong.
- **`if __name__ == "__main__":`** lets a test import my functions without
  running the whole report.

## Decisions I made

- December 15, 2026: add a legend for what each likelihood and impact score (1
  to 5) means. Without one, two people could score the same risk differently.
- December 15, 2026: record a risk threshold in the README at stage 3 (for
  example, "High and above needs a treatment plan and an owner"), without code.
  After stage 5, add a check that flags risks at or above the threshold with no
  owner or no treatment, if time allows. I wanted the core report working first.
- December 15, 2026: decide on quantitative scoring (ALE) after the core stages
  and the threshold check. It was the largest addition, so it was the first to
  cut. Fallback if there is no time: one line in the write-up on how the
  register could be made quantitative.
- December 15, 2026: the legend and the threshold line are drafted together at
  stage 3, so the wording is chosen once.
- December 15, 2026: count harm to reputation in the impact scale, and let a
  lower-scored risk be raised above the threshold. An offensive or misleading
  website defacement can do serious harm to a brand, so I raised the impact of
  R-14 from 2 to 4 in the sample data and updated the expected results.
- December 16, 2026: leave quantitative scoring (ALE) out of the code and
  explain it in the README instead. Most risk registers use ratings, and the
  sample data has no costs to work from.
- December 17, 2026: move the risk threshold from the score to the KRI. This
  replaces the December 15 threshold decision. The old score rules are now the
  risk treatment policy.
- December 17, 2026: act when a KRI reaches its threshold, not only when it goes
  above it. The threshold is the point where action is needed, so reaching it
  counts.

## Test results

- **Report:** I ran it on `risk_register_sample.csv` with the report date
  2026-10-15. The ranking, bands, overdue reviews, KRI lists and summary match
  `expected_output.txt`. R-12 and R-13 are reported as bad rows.
- **Chart:** the bars show 1 Low, 3 Medium, 6 High and 2 Critical, which also
  matches.
- **Automated tests:** all 15 pass. They cover the edges of each band, the
  score, valid and invalid inputs, and rising, falling and steady KRIs.
- **Not covered by automated tests:** reading the file, the overdue list, the
  threshold comparison and the chart. I checked those by comparing the output.

## Where I corrected the AI assistant

I used an AI assistant as a tutor on this project. Its advice on risk was not
always right, and these are the points I challenged:

- **Reputation was missing from the impact scale.** The draft scale scored
  website defacement as minor. I pointed out that an offensive or misleading
  defacement can do serious harm to a brand, so reputation was added.
- **Every risk needs an owner.** The draft policy only required an owner for
  High and Critical risks. I questioned it, and the policy now covers every
  risk.
- **The threshold belongs to the KRI.** The assistant tied the threshold to the
  risk score and treated KRIs as a separate measurement. I argued that this made
  no sense: if a KRI shows that a risk is rising, the point where you act has to
  be on that same KRI. Otherwise, you should be watching the other measurement
  instead. It took several rounds to settle, and the register was redesigned
  around it.
