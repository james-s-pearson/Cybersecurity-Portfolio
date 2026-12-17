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

import matplotlib.pyplot as plt
import csv
from datetime import date, timedelta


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

def get_duedate(risk):
    return risk["review_due"]

def get_change(before, now):
    if now > before:
        return "Rising"
    elif now < before:
        return "Falling"
    else:
        return "Steady"

def cal_score(likelihood, impact):
    return int(likelihood) * int(impact)

if __name__ == "__main__":
    REPORT_DATE = date.fromisoformat("2026-10-15")
    valid_risks = []
    bad_rows = []
    no_name = []

    with open("risk_register_sample.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for risk in reader:
            if is_approved_value(risk['likelihood']) and is_approved_value(risk['impact']):
                valid_risks.append(risk)
            else:
                bad_rows.append(risk)

    for risk in valid_risks:
        risk["score"] = cal_score(risk['likelihood'], risk['impact'])
        risk["review_due"] = date.fromisoformat(risk["last_reviewed"]) + timedelta(days=int(risk["review_every_days"]))
        risk["kri_change"] = get_change(int(risk["kri_previous"]), int(risk["kri_current"]))

    print("\nValid Risks:")
    ranked_risks = sorted(valid_risks, key=get_score, reverse=True)
    for risk in ranked_risks:
        print(f"{risk['risk_id']} - {risk['title']} - likelihood: {risk['likelihood']} - impact: {risk['impact']} - {risk['owner']} - score: {risk['score']} - {risk_category(risk['score'])}")

    print("\nOverdue Review:")
    ranked_dates = sorted(valid_risks, key=get_duedate, reverse=False)
    for risk in ranked_dates:
        if risk['review_due'] < REPORT_DATE:
            days_late = (REPORT_DATE - risk['review_due']).days
            print(f"{risk['risk_id']} - review was due {risk['review_due']} ({days_late} days overdue)")

    print("\nKRIs At Or Above Threshold:")
    for risk in ranked_risks:
        if int(risk["kri_current"]) >= int(risk["risk_threshold"]):
            print(f"{risk['risk_id']} - {risk['kri']}: {risk['kri_previous']} -> {risk['kri_current']} (threshold {risk['risk_threshold']}) - {risk['kri_change']}")

    print("\nKRIs Rising Toward Threshold:")
    for risk in ranked_risks:
        if risk["kri_change"] == "Rising" and (int(risk["kri_current"]) < int(risk["risk_threshold"])):
            print(f"{risk['risk_id']} - {risk['kri']}: {risk['kri_previous']} -> {risk['kri_current']} (threshold {risk['risk_threshold']})")

    print("\nRegister Summary:")
    high_or_critical = 0
    for risk in valid_risks:
        if risk['score'] >= 10:
            high_or_critical += 1
    print(f"High or Critical: {high_or_critical} of {len(valid_risks)}")
    overdue_review = 0
    for risk in valid_risks:
        if risk['review_due'] < REPORT_DATE:
            overdue_review += 1
    print(f"Overdue reviews: {overdue_review} of {len(valid_risks)} ({overdue_review / len(valid_risks):.0%})")
    for risk in valid_risks:
        if risk["owner"] == "":
            no_name.append(risk["risk_id"])
    print(f"Risks with no owner: {len(no_name)} ({', '.join(no_name)})")
    risk_bands = {"Low": 0, "Medium": 0, "High": 0, "Critical": 0}
    for risk in valid_risks:
        band = risk_category(risk['score'])
        risk_bands[band] += 1

    print("\nBad Rows:")
    for risk in bad_rows:
        print(f"{risk['risk_id']}: likelihood and impact must be whole numbers 1-5 (got '{risk['likelihood']}', '{risk['impact']}')")
    plt.bar(list(risk_bands.keys()), list(risk_bands.values()))
    plt.title("Number of Risks by Band")
    plt.xlabel("Risk band")
    plt.ylabel("Number of risks")
    plt.show()
