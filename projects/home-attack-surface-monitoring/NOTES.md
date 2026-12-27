# Notes

## Monitoring log

- **December 18, 2026, baseline:** first service scan. 11 devices had open
  ports. There was no earlier scan to compare it with.
- **December 19, 2026, router rescan:** port 20005 closed and the other five
  open ports did not change. Expected, because I turned off USB sharing (F-02).
- **December 19, 2026, not yet rescanned:** UPnP and WPS turned off, and HTTPS
  turned on for the settings page. I expect port 1900 to be closed in
  the first weekly scan.
- **Week 1:** a quicker scan of the same 1,000 ports, then a service scan of
  the devices that were new or had moved. Port 1900 was closed (F-01), and the
  hub's port was still open (F-03). Four devices that did not answer the
  baseline answered this time, and all were in my inventory. One device was
  not: a speaker, now added. One device had a new address, which is normal on a
  home network. Nothing else was surprising.

## What went wrong

- **The first scan took about two hours** and ran past the time I had agreed
  with my household. I got their agreement to finish it. The weekly command,
  with fewer retries and no service identification, took about 5 minutes.
- **My inventory had gaps.** I listed the devices that use a smart-home hub,
  but not the hub. The first weekly scan then found a speaker I had not
  listed.
- **My first test of F-03 could not work.** I sent plain requests to a port that
  turned out to be encrypted, so silence proved nothing. I repeated the test
  through the encryption, and it still did not answer.

## Decisions

- **Turn UPnP off on trial, not for good.** Other people play games on this
  network, so they get a week to find problems before I close F-01.
- **Keep F-01 at mitigated after the trial.** Nobody reported a problem, but
  voice chat is still not tested. No complaints is not the same as a test.
- **Stop after one weekly scan.** I am rebuilding this network in my home SOC
  lab, with separate networks and ongoing monitoring. More weekly scans of a
  network about to be replaced would add little. This project is the baseline
  for the rebuild, and the trend belongs to the new network.
- **Turn off USB sharing.** Nobody used it, so there was nothing to lose.
- **Leave F-03 open at Medium.** An encrypted port that does not answer is a
  good sign, not proof.
- **Open nothing on the router for F-03.** Vendor support suggested changes that
  would not have affected a port inside my home network.
- **Publish while findings are open.** My portfolio is built in public, so the
  updates should be too. Identifying details stay out.

## What I learned

- A console can play online without accepting incoming connections, because it
  starts the conversation and the router lets the replies back in.
- One scan is a snapshot, not a full picture. My inventory has more than 60
  devices, and fewer than 30 answered the first scan. Many were asleep, so the
  time I scan matters, and I expect the weekly results to vary.
- My inventory says what should happen and a scan says what is happening. The
  difference between them is the finding.
- Features I never chose to use were turned on, such as USB sharing with nothing
  plugged in. Turning off what I don't use is the easiest fix.
- An old version number is a lead, not proof. Manufacturers can fix a flaw
  without changing the version that a scan reports.
- Nmap's service names can be guesses. A question mark means I need to find out
  for myself.
- A port open inside my home is not the same as a port open to the internet. I
  have to check the router's settings to know which one I have.
- A vendor's answer is a lead too, so I need to test it myself.
- "Not Secure" can appear on an encrypted page. The browser could not verify
  who made the certificate, which is a separate question from encryption.
- Encrypted does not mean password-protected. Encryption hides the conversation;
  it does not check who is connecting.
- Silence is not a result. My first test failed because I was asking in the
  wrong way, not because the port was safe.
- A second Wi-Fi name is not proof of a separate network. My scan still reached
  the smart devices.
- Up to date is not the same as supported. My router's firmware is current, but
  no more fixes are coming.
- An inventory goes stale. A device can join the network without anyone
  updating the list, which is why the scan has to repeat.
- A wide, quick scan to spot changes, then a detailed scan of only what changed,
  turned a two-hour job into minutes.

## Questions I answered along the way

1. **What did the scan find that my inventory missed, and the other way
   around?** The scan found a smart-home hub, and the first weekly scan found
   a speaker. My inventory had a printer, computers and a game console that
   were asleep or did not answer the first scan. I needed both lists to see
   both gaps.
2. **Which finding was the highest risk, and why?** F-03, the hub. I found no
   setting to turn the service off, and I have not confirmed whether it asks for
   a password. I fixed F-02, and F-01 is mitigated.
3. **What can't a scan tell me about a device's security?** Whether its password
   is strong, whether it still gets updates, or who can sign in to its account.
   It also misses devices that are off and ports I did not check. Even what it
   does report can be a guess.
4. **How does this loop mirror a company's vulnerability management program?**
   It follows the same cycle: list the assets, scan them, rate the findings,
   assign an owner, fix, rescan to prove the fix, and repeat. F-02 went through
   the whole cycle. A company does this with far more devices, deadlines for
   each rating, and formal approval to accept a risk.
