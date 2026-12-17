# Notes: Risk Register and KRI Report

## Decisions I made

- December 15, 2026: add a legend for what each likelihood and impact score (1
  to 5) means.
- December 15, 2026: record a risk threshold in the README at stage 3 (for
  example, "High and above needs a treatment plan and an owner"), without code.
  After stage 5, add a check that flags risks at or above the threshold with no
  owner or no treatment, if time allows.
- December 15, 2026: decide on quantitative scoring (ALE) after the core stages
  and the threshold check. Fallback if there is no time: one line in the
  write-up on how the register could be made quantitative.
- December 15, 2026: the legend and the threshold line are drafted together at
  stage 3, so the wording is chosen once.
- December 15, 2026: count harm to reputation in the impact scale, and let a
  lower-scored risk be raised above the threshold. An offensive or misleading
  website defacement can do serious harm to a brand, so I raised the impact of
  R-14 from 2 to 4 in the sample data and updated the expected results.
- December 16, 2026: leave quantitative scoring (ALE) out of the code and
  explain it in the README instead. Most risk registers use ratings, and the
  sample data has no costs to work from.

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
