# Project Manager in a Box (v1.0)

**Version 1.0 · released December 2026.** This folder is always the latest version. To check you have it, compare the version line on the first page of the playbook with the one here. Older versions stay available through this repository’s tags (for example `pm-in-a-box-v0.1`): open the repository on GitHub, choose **Releases** or the branch/tag menu, and pick a tag.

A step-by-step project management playbook for **Hybrid**, **Agile** and **Technical (IT + Security)** projects, with ready-to-use templates and a fill-in-ready Excel workbook for each track, each with a live dashboard. Choose Agile or Hybrid, then add Technical if the project changes production systems, data or access.
By James Pearson · CC BY-NC-SA 4.0 (see `LICENSE.md`).

![Animated tour of ten pages: the playbook, one of its steps, the project charter, the schedule with a Gantt chart, the risk log, the budget, the Dashboard, the status report, the go-live and security checklist, and the closeout report](images/tour.gif)

*Ten of the pages you get. The example project, Project Beacon, is fictional.*

## See it in two minutes

One example project, from the first promise to the final result.

**1. What was promised.** The charter sets the goals, and the sponsor signs it.

![Charter for Project Beacon. Goals: 80% of volunteer shifts booked online, scheduling time cut from 22 to 8 hours a week or less, 400 recurring donors by October 2026, and MFA on every admin account](images/1-charter.png)

**2. How it was tracked.** The Dashboard fills itself in from the other tabs: health, cost, risks and milestones.

![Dashboard for Project Beacon at closeout: overall health Green, 100% of work complete, forecast cost $169K against $185,000 approved, and a Green rating for each of six areas](images/2-dashboard.png)

**3. What was delivered.** The closeout report checks the results against the same goals, including the ones not met yet.

![Closeout report for Project Beacon. Actual results: 61% of shifts booked online, 11 hours a week on scheduling, 327 recurring donors, and MFA on every admin account. Only the MFA goal is marked as met; the other three say Not yet](images/3-closeout.png)

**Want the full files?** Download the [charter](05-Examples/T02-Project-Charter-EXAMPLE-Project-Beacon.docx), the [workbook](05-Examples/Project-Workbook-EXAMPLE-Project-Beacon.xlsx) or the [closeout report](05-Examples/T20-Closeout-Impact-Report-EXAMPLE-Project-Beacon.docx).

## How this was made

I’m a certified project manager (PMP, Certified ScrumMaster), and I designed this around how I run projects. I defined the scope and structure, chose what to include, and made the final decisions on content and wording. I had an AI assistant (Anthropic’s Claude) draft the text and build the templates, workbooks and web book. I reviewed and edited the content, and tested the templates and workbook. For version 1.0, I had the AI do most of the testing: a full read-through, two complete simulated projects (one on each track), formula tests and source checks. Feedback from other project managers is welcome. This project is independent and is not affiliated with or endorsed by Anthropic.

## Status and support

This is **version 1.0**, released as is and without warranty of any kind. It is not legal, financial, security or professional advice. Check anything you rely on, especially the Go-Live Readiness & Security Checklist (T22), against your own organization's rules. I may not be able to answer every question.

**Tested with:** Microsoft Excel for Mac 16 and LibreOffice. This version has not been tested in Google Sheets, where some charts or colors may differ.

## Using this at work

Using the templates and workbook to run your own projects, including at work, is fine. Selling or repackaging them, including them in paid training, or handing them to clients as a product needs my written permission. You can reach me through the links at the bottom of this page.

## Start here

1. **Read the playbook.** For the full web book, download **`Project-Manager-in-a-Box.html`** and open it in your browser: a sidebar table of contents, a **Track** switch (Agile or Hybrid), a **Technical** on/off switch, and download buttons for the templates of the track you choose. On GitHub, open `01-Playbook/Playbook-Preview.md` (Hybrid) or `01-Playbook/Playbook-Preview-Agile.md` (Agile), or download the PDF for your track for clickable links.
2. Open the finished example for your track (the fictional Project Beacon, told once on each track): **`05-Examples/Project-Workbook-EXAMPLE-Project-Beacon.xlsx`** (Hybrid) or **`05-Examples/Project-Workbook-Agile-EXAMPLE-Project-Beacon.xlsx`** (Agile). Then use the blank workbook for your track in `03-Project-Workbook/`. `05-Examples/` also holds five filled-in Word examples for each track: a charter, a final status report, a closeout report, an acceptance sign-off and a change request form.

## What's in the folder

| Folder / file | Contents |
|---|---|
| `Project-Manager-in-a-Box.html` | Web book with both tracks (5 chapters: 33 steps on the Hybrid track, 35 on the Agile track; template library, recovery plays, license) |
| `01-Playbook/Project-Manager-in-a-Box.pdf` | Hybrid track, with the Technical guidance: print/PDF edition with a clickable contents page and PDF bookmarks. For clickable links, download the PDF instead of viewing it on GitHub. |
| `01-Playbook/Project-Manager-in-a-Box-Agile.pdf` | Agile track, with the Technical guidance, in the same format |
| `01-Playbook/Playbook-Preview.md`, `Playbook-Preview-Agile.md` | Markdown previews of the full text for each track, for review and editing |
| `02-Templates/` | T01–T30 (11 Word templates and 19 Excel templates), plus 15 Agile versions whose names end in `-Agile`; each has a built-in usage guide |
| `03-Project-Workbook/` | Blank Project Workbook for each track, with a live dashboard: `Project-Workbook.xlsx` (Hybrid, 22 tabs) and `Project-Workbook-Agile.xlsx` (Agile, 20 tabs) |
| `04-Claude-Skill/` | `project-manager-in-a-box` skill so Claude can run projects using this playbook |
| `05-Examples/` | Worked examples from the fictional Project Beacon, told on each track: the finished workbook, plus a filled-in charter (T02), final status report (T15), closeout report (T20), acceptance sign-off (T21) and change request form (T24) |
| `images/` | The pictures on this page |
| `LICENSE.md` | CC BY-NC-SA 4.0 terms and how to credit |

## What changed

- **v1.0 (December 2026):**
  - **Go-live checklist (T22):** used before every production release, including a pilot. An exception now needs a reason, the sponsor, the Security Lead and an expiry date, and a critical N/A needs a reason. New checks cover user access, service accounts, incident response and who fixes vulnerabilities after go-live. Security logging is now critical.
  - **Security risks:** the business or system owner owns and accepts them, and the Security Lead advises. Step 2.6 adds an example security impact scale.
  - **NIST Cybersecurity Framework 2.0:** Step 2.8 and T22 show which outcomes the Technical steps support.
  - **Acceptance:** the latest decision counts, and earlier ones read Superseded, so accepted work can be rejected later.
  - **Budget:** a line with nothing spent and no forecast yet counts at its planned amount, and the Dashboard says how many there are. Once a line has an actual cost it needs a forecast too, so a forgotten cost can’t make the budget look better than it is. Type 0 when nothing is left to spend. If you paste in rows from v0.3, totals can rise and missing costs turn red.
  - **Risks:** every RAID item counts as open until its status is Closed.
  - **Agile Dashboard:** the schedule turns Red when the end date passes with work left, and Amber when the Sprint Log is out of date or velocity is zero. A release or milestone that will miss the end date is also Red, and one past its own date is Amber. The budget turns Amber when the forecast needs more sprints than the Release Plan holds.
  - **Requirements:** a requirement you drop (priority Won't) reads "Won't this time" and no longer lowers the scope rating. It still counts in the "in total" figure.
  - **Hybrid Dashboard:** the schedule turns Red when the plan finishes after the target finish date, and Amber when a task is blocked. The insight gives the planned finish date. An open milestone later than its baseline is Amber.
  - **Late work stays visible:** planned % follows the saved baseline, so moving a late task to a new date no longer hides the slip. The Dashboard says when no baseline is saved.
  - **Not rated:** until there are dates to judge (a Schedule, or a planned sprint on the Agile track), a budget and at least one RAID item, the Dashboard says Not rated instead of Green. If the project has no budget, type 0 in Setup.
  - **Planning gate (Step 2.10):** says what to send the sponsor, and the baselines are now saved there, after approval.
  - **Wrong entries are refused:** cells that formulas read accept only a number, a real date or a word from their list, and gray cells can't be typed over.
  - **Check rows:** pasting skips those checks, so a wrong entry, an open risk with no score, a missing cost, a repeated ID, an ID that doesn't exist in the tab it points to, or a row that isn't counted turns red. The Dashboard says Check rows instead of Green, and names the tab. The go-live checklist (T22) says CHECK ROWS instead of GO.
  - **Lists and tabs:** the Lists tab marks which words you can change. If a tab that others need is deleted, the Dashboard says so. Hide tabs you don't use instead.
  - **Sorting is safe:** you type the IDs in the RAID and Environment tabs, so an ID stays with its row. The forecast goes by sprint number, and acceptance by date, whatever order the rows are in.
  - **Risks that happen (Step 3.5):** close the risk and add an issue row with a new ID, so the history stays.
  - **Sensitive entries (T03, T28):** where to keep them when the workbook is shared.
  - **Schedule:** summary rows no longer show Behind, finish dates skip the public holidays you list, and IDs such as 2.1 and 2.10 are no longer mixed up in Excel.
  - **Definition of Done:** acceptance is no longer part of it, because it is a separate decision.
  - The Release Plan status is now Canceled. Rows from v0.3 still count.
  - The web book and PDFs carry their own fonts, so they look the same everywhere, and the web book no longer contacts Google Fonts.
  - **Charter (T02):** the Technical track's systems, data classification and environments now have a place.
  - **Statement of work (T14):** confidentiality, who owns the work, subcontractors and ending the contract early.
  - **Closeout report (T20):** a technical handover section for residual risks, architecture and technical debt.
  - Printing: each workbook tab now fits the page width, and the header and footer no longer overlap.
  - Word templates mark their table header rows, so screen readers announce the columns and long tables repeat them on each page.
  - A README in each folder, a skip link and a narrow-screen fix in the web book, and wording updates throughout.
- **v0.3 (November 2026):**
  - A new **Agile track** for projects that run entirely in sprints, inside three limits set before work starts: an end date, a budget and an out-of-scope statement. The web book switches between Agile and Hybrid, with a separate Technical switch; each track has its own PDF, preview, workbook and examples.
  - On the Agile track: the Agile Project Manager role, two Agile-only steps (3.8 Refine the backlog, 3.9 Release an increment), a release plan and forecast in place of the WBS and schedule, requirements grouped into features, and change control that protects the three limits.
  - 15 Agile template files (names end in `-Agile`) and an Agile Project Workbook (20 tabs) whose Dashboard forecasts the finish from velocity.
  - Project Beacon retold on the Agile track, with its own workbook and five Word examples.
  - The Delivery Approach worksheet (T04) now chooses the track: Agile or Hybrid, with Technical yes or no.
  - The web book's workbook panel now lists the 22 Hybrid tabs correctly, and long links no longer widen the page on phones.
- **v0.2 (November 2026):**
  - Eight new templates, each also a tab in the workbook (now 22 tabs), apart from the Word form: Acceptance Log (T23), Change Request Form (T24, Word), Backlog (T25), Sprint Backlog (T26), Sprint Log (T27), Environment Log (T28), WBS Dictionary (T29) and Activity List (T30).
  - Plan-driven work can be broken into activities in the Activity List (T30), which calculates each work package's % complete.
  - T06 is now the Requirements Register, and its file is renamed from `T06-Requirements-Register-Product-Backlog.xlsx` to `T06-Requirements-Register.xlsx`. Each requirement names one approver and one acceptor and gets a calculated status. The work that delivers it is tracked as backlog items in T25.
  - Acceptance is recorded in one log for sprint items, work packages and requirements, linked by requirement and WBS IDs, so plan-driven and sprint work are tracked in the same place.
  - The change log analyzes impact in six areas (scope, schedule, cost, risk, quality, resources), and the new form is for projects with a change board or other approval process.
  - Changes to the Definition of Done are recorded in the Decision Log.
  - The Dashboard adds velocity and burn-up charts from the Sprint Log.
  - New Appendix E, "Recovery plays by cause". License & credits moves to Appendix F.
  - A filled-in Project Beacon example of the Change Request Form.
- **v0.1 (October 2026):** first public release. Playbook (5 chapters, 33 steps), 22 templates, Project Workbook, Claude skill, and the Project Beacon examples.

Every file also carries a link back to this folder, so a copy you saved earlier can find the latest version.

Questions or improvements? I'd love to hear how it goes.

**Find me online:** [LinkedIn](https://www.linkedin.com/in/jamespearson1562) · [GitHub](https://github.com/james-s-pearson) · [Portfolio repository](https://github.com/james-s-pearson/Cybersecurity-Portfolio)
