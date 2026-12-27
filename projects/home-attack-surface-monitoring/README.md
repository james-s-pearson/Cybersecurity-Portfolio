# Home Network Attack-Surface Monitoring

> **Status:** complete. The assessment and the first weekly scan are done.
> Ongoing monitoring continues in my home SOC lab, where the network is being
> rebuilt.

I assessed my own home network the way a small vulnerability management program
would: agree on the rules, list what should be there, scan for what is there,
then rate, fix and rescan.

**Start here:** [FINDINGS.md](FINDINGS.md) has the four findings, with the
evidence and the status of each.

## Why this project

Running a port scanner is easy. The useful part is what happens around it:
getting permission, knowing what you own, deciding what matters, fixing it and
proving the fix. Vulnerability management and GRC teams do the same work at a
larger scale.

## Results

- **11 devices** had at least one open port among the 1,000 TCP ports checked.
- **4 findings**, all rated Medium: 1 closed, 1 mitigated, and 2 open with a
  planned fix.
- **The first weekly scan** took about 5 minutes, against about 2 hours for the
  baseline. It confirmed the UPnP fix and found a speaker missing from my
  inventory.
- **No path in from the internet** was found in the router settings I checked:
  port forwarding, DMZ, UPnP and remote management are all off or empty.
- **Biggest lesson:** the gap between my inventory and the scan was as useful as
  the list of open ports. Both scans found a device I had not listed.

## What is in this folder

- **[RULES_OF_ENGAGEMENT.md](RULES_OF_ENGAGEMENT.md):** what I agreed to before
  scanning.
- **[FINDINGS.md](FINDINGS.md):** inventory versus scan, and the findings
  register.
- **[HARDENING_CHECKLIST.md](HARDENING_CHECKLIST.md):** the baseline I worked
  through, with the results.
- **[NOTES.md](NOTES.md):** the monitoring log, what went wrong, my decisions
  and what I learned.

These are sanitized copies. Addresses, device names, models and the full
inventory are left out. Raw scans stay on my computer.

## Stages

- [x] 1. Write the rules of engagement and get the household's agreement.
- [x] 2. List every device I expect, before scanning.
- [x] 3. Run a discovery scan and match it to the inventory.
- [x] 4. Run a service scan.
- [x] 5. Record and rate the findings.
- [x] 6. Fix what I can, and rescan to prove it. One fix is proven, one is
  mitigated, and two findings are open.
- [x] 7. Monitor: the first weekly scan is compared with the baseline and
  logged. Ongoing monitoring continues in my home SOC lab.

**Done when:** the first weekly scan is compared and logged, and every finding
is closed or has an owner, a plan and a target. I planned three weekly scans,
then stopped after one because the network is being rebuilt; see
[NOTES.md](NOTES.md).

## How this was made

I ran the scans, changed the settings and made the decisions. For security
reasons, AI (Claude Code) never had access to my raw scan results, network
device information or conversations with vendor support, only to what I chose to
share. It provided guidance on the steps and on how to approach interpreting the
results, and assisted in drafting this report.

## Security+ connection

Topics this project builds, using SY0-701 objectives:

- **2.2:** attack surface
- **4.1:** hardening
- **4.2:** asset management
- **4.3:** vulnerability management, from identification to validation
- **5.5:** assessments and rules of engagement

## Skills practiced

- Writing a scope and getting permission before testing
- Discovery and service scans with Nmap
- Comparing an inventory with scan results
- Rating findings with a reason, and saying what is not confirmed
- Proving a fix with a rescan
- Removing identifying details before publishing

## Requirements

- Nmap
- A network you own, and the agreement of everyone who uses it

## Usage

The two scans, with a placeholder for the address range:

```sh
nmap -sn YOUR_RANGE -oA discovery
nmap -sV YOUR_RANGE -oA services
```

The first finds devices that answer. The second checks the default 1,000 TCP
ports on each one and tries to identify the services.

## Notes

See [NOTES.md](NOTES.md) for what went wrong and what I learned.
