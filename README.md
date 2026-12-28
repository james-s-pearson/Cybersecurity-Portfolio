# Cybersecurity Portfolio

Original projects and learning work that apply project management, Python and
hands-on testing to everyday security work: running security projects, tracking
controls, managing risk, prioritizing vulnerabilities and analyzing logs. They
are built in stages, using safe sample data or my own systems, and documented
with notes on what went wrong and what I learned.

## About me

I am James Pearson, a PMP-certified project manager and Certified ScrumMaster
with a background in client success, consulting and delivery, moving into
cybersecurity. I am focusing on security project and program management, and
on customer-facing roles at security and GRC (governance, risk and
compliance) software companies. I am studying for the CompTIA Security+. Longer
term I am interested in penetration testing and web application security.

This repository shows both halves of that combination: security work run as a
well-managed project, and security knowledge applied with code.

My hands-on cybersecurity learning includes working through security
fundamentals, practicing on TryHackMe and building a coding environment for the
languages and formats that show up throughout security work. [The story of
building it](foundations/lazyvim-ide/lazyvim-playground-story.md) shows how I
test, document and use AI along the way.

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
- Learning paths completed (certificates of completion):
  - [Cyber Security 101 (THM-N520VATOUS)](https://tryhackme-certificates.s3-eu-west-1.amazonaws.com/THM-N520VATOUS.pdf),
    August 14, 2026, 45 h 23 min
  - [Pre Security (THM-JG3XUUDTJM)](https://tryhackme-certificates.s3-eu-west-1.amazonaws.com/THM-JG3XUUDTJM.pdf),
    December 3, 2025, 7 h 38 min

## Projects

Projects are added here as I start them, and each is built in the open: the
commit history, here or in the project's own repository, shows the work as it
happens.

- **[Foundations](foundations/)**: how I learned Python for security. My
  thirteen Python exercises, the write-ups of the coding environment I built
  (a how-to guide and a story) and its safe test files are published, along
  with a guide to setting up a clean Kali VM for investigating real-world
  software bugs.
- **[Project Manager in a Box](project-manager-in-a-box/)**: a project
  management playbook with 45 templates, two workbooks and a Claude skill, for
  agile, hybrid and technical (IT and security) projects. I designed and
  directed it, an AI assistant generated it, and I review and edit it. Version
  0.3, under its own licence (see [Licence](#licence)).
- **[Released software](released-software/)**: open-source software I
  designed, directed and released, each with a write-up: Treelights, an
  Obsidian plugin for code highlighting with security features, and Neon
  Alley, an Obsidian theme. Both are listed in Obsidian's community
  directory. An AI assistant generated the code, and I tested every version.
- **[Risk register and KRI report](projects/risk-register-kri-report/)**:
  a Python command-line tool that scores and ranks risks, flags overdue
  reviews, reports key risk indicators and charts the results. See
  [the code](projects/risk-register-kri-report/risk_register_report.py#L27).
- **[Home network attack-surface monitoring](projects/home-attack-surface-monitoring/)**:
  an assessment of my own home network with Nmap: rules of engagement, an
  inventory, rated findings, fixes, a rescan and a first weekly scan. Complete;
  monitoring continues in my home lab.
- **[Third-party security posture assessor](projects/third-party-security-posture-assessor/)**:
  a Python tool that scores vendors' public security signals (email
  authentication, TLS certificates and HSTS, a security contact) against a
  documented methodology, and writes a vendor risk report with follow-up
  questions. In progress.

## Roadmap

Planned work. Each item moves into the Projects section when I start it. The
CompTIA Security+ is my priority until my exam, so I may take these out of
order, as time allows.

1. **Security project case study:** a fictional multi-factor authentication
   rollout run as a project (charter, RAID log, status report, lessons
   learned), plus a customer success plan from the vendor's side.
2. **Control evidence tracker (Python):** a status report on security
   controls, using NIST CSF 2.0 style IDs.
3. **Vulnerability SLA report (Python):** remediation deadlines by severity
   and a "fix first" list.
4. **Password policy and breach check (Python, web API):** NIST SP 800-63B
   rules and a privacy-preserving breach lookup.
5. **Failed-login detector (Python):** brute-force detection mapped to MITRE
   ATT&CK T1110.

Alongside these:

- **TryHackMe write-ups:** skill summaries from retired rooms, with no flags
  or answers.
- Two short practice exercises (a file integrity checker and a local port
  checker) that support my Security+ study, and a web security and bug bounty
  side track.

## Where each project fits

- **Security project and program management:** Project Manager in a Box, the
  case study, and the control evidence tracker, risk register and
  vulnerability reports, which produce the status reports and risk views a
  security project manager works with.
  The released software, Treelights and Neon Alley, shows the same
  discipline on real public releases: requirements, release gates and an
  external review.
- **Customer-facing roles at security and GRC vendors:** Project Manager in a
  Box and the case study's customer success plan (running a deployment as a
  project), the control and risk projects (what GRC platforms do for
  customers), the vendor risk assessor (vendor risk is a daily customer
  conversation at security vendors), and the password policy project
  (hands-on web API work).
- **GRC:** the control evidence tracker, risk register, vendor risk assessor,
  home network assessment, vulnerability report and password policy projects.
- **SOC:** the home network assessment, vulnerability report and failed-login
  detector, plus my TryHackMe work.
  Treelights also flags indicators of compromise, leaked secrets and hidden
  characters in security notes.

Each project's README will also list the Security+ topics it builds.

## What each project will contain

- `README.md`: what it does, why it matters, how it was made (including any AI
  use), its Security+ connection, the stages and the sample data.
- The work itself: a Python file that starts with the prompt, document
  templates, or an assessment with its findings.
- For coding projects, safe sample input, and usually an `expected_output.txt`
  to check results against.
- `NOTES.md`: what went wrong, what I learned and the decisions I made.

## Safety and ethics

- All data is either made up (passwords, logs, companies) or real and sanitized,
  with identifying details removed.
- Anything that touches a network runs against my own systems and network, or
  against systems I have written permission to test.
- No secrets, keys or real credentials are ever committed.
- Any bug bounty work will follow each program's published scope and rules,
  and findings will be reported responsibly.
- TryHackMe write-ups will cover retired rooms only, and will never include
  flags, answers or exam material.

## Requirements

- Python 3.13
- The standard library for most projects
- `matplotlib` for the risk register chart
- `requests` for the projects that call web APIs
- `pytest` for the tests
- Nmap for the home network project

Each project's README explains how to run it.

## Licence

Released under the [MIT License](LICENSE), except the
[`project-manager-in-a-box`](project-manager-in-a-box/) folder, which has its
own license (CC BY-NC-SA 4.0) in
[`LICENSE.md`](project-manager-in-a-box/LICENSE.md) in that folder.
