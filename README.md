# Cybersecurity Portfolio

Original projects and learning work that apply project management, Python and
hands-on testing to everyday security work: running security projects, tracking
controls, managing risk and prioritizing vulnerabilities. They are built in
stages, using safe sample data or my own systems, and documented with notes on
what went wrong and what I learned.

## About me

I am James Pearson, a PMP-certified project manager and Certified ScrumMaster
with a background in client success, consulting and delivery, moving into
cybersecurity. My client work has included onboarding and training clients,
handling confidential data, managing user access and working with a client's
teams on GDPR compliance. I am studying for the CompTIA Security+.

I use AI openly, and the scope of its use depends on the deliverable. Where the
code itself is the deliverable, as in my Python exercises and projects, I write
it myself, and an AI assistant (Claude) only gives hints and reviews my work.
Where the project is the deliverable, as with my LazyVim coding environment
and Project Manager in a Box, an AI assistant drafts the code or documents,
and I direct, test and edit them. Each project's README explains how AI was
used.

- LinkedIn: [linkedin.com/in/jamespearson1562](https://www.linkedin.com/in/jamespearson1562)
- GitHub: [james-s-pearson](https://github.com/james-s-pearson)

## Certifications

<a href="https://www.credly.com/badges/f65e632b-0d78-4aa1-b1f5-122cacaba289/public_url"><img src="certifications/PMP-badge.png" alt="PMP badge" width="80"></a>
<a href="https://certification.scrumalliance.org/accounts/1711812-james-pearson/certifications/2025616-csm"><img src="certifications/CSM-badge.png" alt="CSM badge" width="80"></a>

- **Project Management Professional (PMP)**, Project Management Institute,
  granted July 2026, valid to July 2029:
  [verify on Credly](https://www.credly.com/badges/f65e632b-0d78-4aa1-b1f5-122cacaba289/public_url),
  [certificate (PDF)](certifications/PMP-Certificate.pdf)
- **Certified ScrumMaster (CSM)**, Scrum Alliance, issued December 2024,
  renewed November 2026, active through December 2028:
  [verify on Scrum Alliance](https://certification.scrumalliance.org/accounts/1711812-james-pearson/certifications/2025616-csm),
  [certificate (PDF)](certifications/CSM-Certificate.pdf)

### In progress

- **CompTIA Security+ (SY0-701):** target January 2027.

### Course badges

<a href="https://www.credly.com/badges/280b0280-fc18-4b28-a18c-c68f5b394687/public_url"><img src="certifications/Cisco-Intro-to-Cybersecurity-badge.png" alt="Cisco Introduction to Cybersecurity badge" width="80"></a>

- **Introduction to Cybersecurity**, Cisco Networking Academy, issued
  November 2026:
  [verify on Credly](https://www.credly.com/badges/280b0280-fc18-4b28-a18c-c68f5b394687/public_url)

## TryHackMe

I build hands-on security skills on TryHackMe. Figures as of December 15, 2026.

- Profile: [tryhackme.com/p/JamesPearson](https://tryhackme.com/p/JamesPearson)
- Global ranking: top 2% of over 9 million learners
- Rooms completed: 121
- Badges earned: 24
- Activity: 1,857 events in the last year
- SOC simulations: investigated, reported and escalated alerts using Splunk
- Learning paths completed (certificates of completion):
  - [Cyber Security 101 (THM-N520VATOUS)](https://tryhackme-certificates.s3-eu-west-1.amazonaws.com/THM-N520VATOUS.pdf),
    August 14, 2026, 45 h 23 min
  - [Pre Security (THM-JG3XUUDTJM)](https://tryhackme-certificates.s3-eu-west-1.amazonaws.com/THM-JG3XUUDTJM.pdf),
    December 3, 2025, 7 h 38 min

## Skills and tools

The links go to the work that shows each skill.

- **Vulnerability assessment and remediation:**
  [rated findings, fixes and a rescan](projects/home-attack-surface-monitoring/FINDINGS.md),
  under [rules of engagement](projects/home-attack-surface-monitoring/RULES_OF_ENGAGEMENT.md)
  adapted from NIST SP 800-115
- **Security controls and hardening:**
  [a home network checklist](projects/home-attack-surface-monitoring/HARDENING_CHECKLIST.md)
  showing what was fixed, already in place or accepted
- **Risk management and reporting:**
  [scoring, KRIs and a treatment policy](projects/risk-register-kri-report/README.md#kris-and-thresholds),
  with [the decisions behind them](projects/risk-register-kri-report/NOTES.md)
- **Vendor risk:**
  [an assessment methodology](projects/third-party-security-posture-assessor/METHODOLOGY.md)
  covering SPF, DMARC, TLS and HSTS, with its limits and sources
- **Supply-chain security:**
  [controls for third-party code and signed releases](released-software/treelights-plugin/treelights-plugin-writeup.md#case-study-1-supply-chain-due-care)
- **Threat indicators and secrets:**
  [a plugin I designed and directed](released-software/treelights-plugin/treelights-plugin-writeup.md#security-features)
  that flags indicators of compromise, CVE and MITRE ATT&CK IDs, leaked secrets
  and hidden instructions aimed at AI tools
- **Directing AI-generated work:**
  [requirements, testing and release checks](released-software/neon-alley-theme/neon-alley-theme-writeup.md#directing-ai-generated-work)
- **Project management:**
  [a playbook and 45 templates](project-manager-in-a-box/), including change
  control, RAID logs and a go-live security checklist
- **Documentation:**
  [project notes](projects/home-attack-surface-monitoring/NOTES.md) on mistakes,
  lessons and decisions, and two setup guides, made with AI assistance and
  tested from a clean start:
  [a coding environment](foundations/lazyvim-ide/lazyvim-playground-howto.md) and
  [an isolated Kali VM](foundations/clean-hunting-vm/clean-hunting-vm-guide.md)
- **Python and web APIs:**
  [an API client](foundations/python-exercises/Ex13_quizzing_game.py#L99) and
  [automated tests](projects/risk-register-kri-report/test_risk_register_report.py)
- **Tools:** Nmap, Splunk, Burp Suite, Kali Linux, VMware Fusion, Git, GitHub,
  Jira

## Projects

Projects are added here as I start them and built in the open. The commit
history, here or in the project's own repository, shows how each one has changed
since.

### Security and risk

- **[Home network attack-surface monitoring](projects/home-attack-surface-monitoring/)**:
  an assessment of my own home network with Nmap: rules of engagement, an
  inventory, rated findings, fixes, a rescan and a first weekly scan. Complete;
  monitoring continues in my home lab.
- **[Risk register and KRI report](projects/risk-register-kri-report/)**:
  a Python command-line tool that scores and ranks risks, flags overdue
  reviews, reports key risk indicators and charts the results. See
  [the code](projects/risk-register-kri-report/risk_register_report.py#L27).
- **[Third-party security posture assessor](projects/third-party-security-posture-assessor/)**:
  a Python tool that scores vendors' public security signals (email
  authentication, TLS certificates and HSTS, a security contact) against a
  documented methodology, and writes a vendor risk report with follow-up
  questions. In progress.

### Project delivery

- **[Released software](released-software/)**: open-source software I
  designed, directed and released, each with a write-up: Treelights, an
  Obsidian plugin for code highlighting with security features, and Neon
  Alley, an Obsidian theme. Both are listed in Obsidian's community
  directory. An AI assistant generated the code, and I tested every version.
- **[Project Manager in a Box](project-manager-in-a-box/)**: a project
  management playbook with 45 templates, two workbooks and a Claude skill, for
  agile, hybrid and technical (IT and security) projects. I designed and
  directed it, an AI assistant generated it, and I review and edit it. Version
  0.3, under its own license (see [License](#license)).

### Technical foundations

- **[Foundations](foundations/)**: how I learned Python for security. My
  thirteen Python exercises, ending with a
  [web API client](foundations/python-exercises/Ex13_quizzing_game.py#L99) that
  handles timeouts, errors and rate limits; the write-ups of the coding
  environment I built
  ([a how-to guide](foundations/lazyvim-ide/lazyvim-playground-howto.md) and
  [a story](foundations/lazyvim-ide/lazyvim-playground-story.md)) and its safe
  test files; and a guide to setting up a clean Kali VM for investigating
  real-world software bugs.

## Where each project fits

- **Security project and program management:** Project Manager in a Box, the
  home network assessment (scope, permission, findings with owners, and targets
  for the open ones), and the risk register, which produces the kind of risk
  view a security project manager works with.
  The released software, Treelights and Neon Alley, shows the same
  discipline on real public releases: requirements, release gates and an
  external review.
- **Customer-facing roles at security and GRC (governance, risk and compliance)
  vendors:** Project Manager in a Box (running a deployment as a project), the
  risk register (what GRC platforms do for customers) and the vendor risk
  assessor (vendor risk is a daily customer conversation at security vendors).
- **GRC:** the risk register, vendor risk assessor and home network assessment.
- **SOC:** the home network assessment, plus my TryHackMe work.
  Treelights also flags indicators of compromise, leaked secrets and hidden
  characters in security notes.

Each README in [projects](projects/) also lists the Security+ topics it builds.

## What each project contains

Each folder in [projects](projects/) has:

- `README.md`: what it does, why it matters, how it was made (including any AI
  use), its Security+ connection, the stages and the sample data.
- The work itself: a Python file that starts with the prompt, or an assessment
  with its findings.
- For coding projects, safe sample input and a file of expected results to check
  against.
- `NOTES.md`: what went wrong, what I learned and the decisions I made.

## Safety and ethics

- All data is either made up (passwords, logs, companies) or real and sanitized,
  with identifying details removed.
- Anything that touches a network runs against my own systems and network, or
  against systems I have written permission to test.
- No secrets, keys or real credentials are ever committed.

## Requirements

- Python 3.13
- The standard library for most projects
- `matplotlib` for the risk register and typing speed charts
- `requests` for the exercise that calls a web API
- `pytest` for the tests
- Nmap for the home network project

Each project's README explains how to run it.

## License

Released under the [MIT License](LICENSE), except the
[`project-manager-in-a-box`](project-manager-in-a-box/) folder, which has its
own license (CC BY-NC-SA 4.0) in
[`LICENSE.md`](project-manager-in-a-box/LICENSE.md) in that folder.
