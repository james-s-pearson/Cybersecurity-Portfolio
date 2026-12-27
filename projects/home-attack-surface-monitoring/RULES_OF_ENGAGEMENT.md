# Rules of engagement

Adapted from the rules of engagement template in NIST SP 800-115, Appendix B. I
wrote these before the first scan.

## Purpose

I am assessing my own home network to find out what is connected to it, what
each device exposes, and what I should fix.

## Scope

Every device connected to my home network, except laptops owned by an employer,
client or school. Those are disconnected during scans or excluded by address.
The address range is recorded privately. If I segment the network later, I will
update these rules before scanning the new segments.

## Schedule

- First scan: December 18, 2026.
- Weekly scans: three weeks after the baseline, with an optional fourth.
  Results are labeled by week. I stopped after the first, because the network
  is being rebuilt (see NOTES.md).
- Anything outside the schedule needs the household's agreement first, and is
  recorded. This happened three times: to finish the first scan, to rescan a fix
  and to check one finding more closely.

## Authorization

I am responsible for the network and do all the testing. The whole household
agreed on December 17, 2026, to the first scan and to future scans.

## Limits

- I will not exploit any weakness I find.
- I will not guess passwords. I will log in only to my own devices, or to
  another household member's device with their permission, and only to check or
  change its settings.
- I will not do denial-of-service or stress testing.
- I will capture traffic only from my own smart devices and lab equipment, not
  from other people's phones or computers.
- I will not test employer VPNs, internet provider equipment beyond my own
  router, neighbors' networks, or any address outside my home range.

## If something goes wrong

If a device stops responding or the network is disrupted, I will stop the scan,
restore service and note what happened. I will leave that device out of further
scans until I understand the cause.

## Data handling

Raw scans and traffic captures stay on my computer, in a private folder that is
excluded from Git. I will delete captures once I have recorded my findings.
Before publishing anything, I remove addresses, device names, personal names and
models.
