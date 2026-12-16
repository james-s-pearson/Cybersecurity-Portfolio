#########################################################################
#              Project 03: Risk Register and KRI Report
#########################################################################
#
## Prompt
## Read a risk register (risk, likelihood, impact, owner, treatment, last
## review, review frequency), score each risk, rank them, flag overdue
## reviews, report key risk indicators, and draw a chart of risks by band.
#
## Scoring rule for the sample
## score = likelihood x impact (each 1-5)
## bands: 1-4 Low, 5-9 Medium, 10-16 High, 20-25 Critical
#
## Stages
## 1. Read the register and print each risk.
## 2. Validate likelihood and impact; report bad rows.
## 3. Score, band and rank the risks.
## 4. Flag overdue reviews.
## 5. Calculate the KRIs.
## 6. Draw the chart of risks by band.
## 7. Add pytest tests for scoring and banding.
#
## Sample data: risk_register_sample.csv. Compare with expected_output.txt,
## using the report date 2026-10-15.
#
#########################################################################
#                            My Code
#########################################################################

import csv


def is_approved_value(text):
    try:
        score = int(text)
        return 1 <= score <=5
    except ValueError:
        return False

def risk_category(value):
    if value <= 4:
        return "Low"
    elif value <= 9:
        return "Medium"
    elif value <=16:
        return "High"
    else:
        return "Critical"

def get_score(risk):
    return risk['score']

valid_risks = []
bad_rows = []

with open("risk_register_sample.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for risk in reader:
        if is_approved_value(risk['likelihood']) and is_approved_value(risk['impact']):
            valid_risks.append(risk)
        else:
            bad_rows.append(risk)

for risk in valid_risks:
    risk["score"] = int(risk['likelihood']) * int(risk['impact'])

ranked_risks = sorted(valid_risks, key=get_score, reverse=True)

print("\nValid Risks:")
for risk in ranked_risks:
    print(f"{risk['risk_id']} - {risk['title']} - likelihood: {risk['likelihood']} - impact: {risk['impact']} - {risk['owner']} - score: {risk['score']} - {risk_category(risk['score'])}")

print("\nBad Rows:")
for risk in bad_rows:
    print(f"{risk['risk_id']}: likelihood and impact must be whole numbers 1-5 (got '{risk['likelihood']}', '{risk['impact']}')")
