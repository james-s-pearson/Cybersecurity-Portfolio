# Findings

From a service scan on December 18, 2026, and follow-up checks on December 19.
Nmap checked its default 1,000 TCP ports on each device.

## Inventory versus scan

I listed every device before scanning, with an owner and whether it should
accept incoming connections. This table groups them by type, without counts.

| Asset group              | Owner     | Expected open? | Observed                    | Result                      |
| ------------------------ | --------- | -------------- | --------------------------- | --------------------------- |
| Household router         | Household | Yes            | 6 open ports                | F-01, F-02, F-04            |
| Other routers            | Me        | Yes            | Not fully scanned           | Scan still to do            |
| Printer                  | Household | Yes            | Asleep, did not answer      | Scan when awake             |
| TVs, streaming, speakers | Mixed     | Yes            | Streaming and speaker ports | Looks normal, not confirmed |
| Computers                | Mixed     | No             | Asleep during the scan      | Scan when awake             |
| Phones, tablets, watches | Mixed     | No             | Open ports on two devices   | Looks normal, not confirmed |
| Game consoles            | Mixed     | No             | One did not answer          | Scan when on; see F-01      |
| Smart-home hub           | Me        | Not listed     | Open ports                  | F-03                        |
| Lights                   | Me        | Unsure         | No open ports found         | No action                   |

I identified every device that answered the discovery scan. The hub was the one
device missing from my inventory: I had listed the devices that use it, but not
the hub itself. The first weekly scan found a second gap, a speaker, which I
have added to my inventory.

## Register

### F-01: UPnP was on, and the service reported an old version

- **Device:** household router
- **Owner:** household
- **Found:** port 1900 was open and reported MiniUPnP 1.8.
- **Why it matters:** UPnP lets a device open a port on the router without
  asking. The reported version falls in the range affected by CVE-2019-12107
  (memory leak) and CVE-2019-12108 (crash). I did not confirm that this router
  is affected.
- **Also seen:** a game console had used UPnP to open a port, although my
  inventory said it should not accept incoming connections.
- **Rating:** Medium, provisional. The flaws are published, but not confirmed
  here.
- **Fix:** turned UPnP off on December 19, 2026.
- **Test:** an online game on that console still connected and played. Voice
  chat is not tested yet.
- **Week 1:** port 1900 was closed, and nobody in the household reported a
  problem.
- **If it causes problems:** turn UPnP back on and accept the risk with a
  reason, or open only the ports the console needs.
- **Status:** mitigated. I will close it once voice chat is tested.

### F-02: A port I could not identify

- **Device:** household router
- **Owner:** household
- **Found:** port 20005 was open. Nmap's only answer was a guess.
- **Why it matters:** this port is known for NetUSB, which shares USB devices
  over the network. CVE-2021-45608 affects NetUSB on some routers.
- **Rating:** Medium, provisional. The possible impact is high, but the service
  was not confirmed.
- **Cause:** USB sharing was on, with nothing plugged in. Nobody used it.
- **Fix:** turned off the USB sharing features on December 19, 2026.
- **Evidence:**
  - Before: 6 ports open, 994 closed
  - After: 5 ports open, 995 closed, and the other five did not change
- **Not confirmed:** which of the USB features used the port, and whether it was
  NetUSB.
- **Status:** closed, confirmed by a rescan

### F-03: A smart-home hub accepts connections on the home network

- **Device:** smart-home hub
- **Owner:** me
- **Why it matters:** if the service needs no password, anyone on the home
  network could use it.
- **Checked:** I connected as someone on the home network without a password.
  The service is encrypted (TLS 1.2), and it sent nothing back to my requests.
  That is a good sign, but it does not prove that a password is required.
- **Internet exposure:** I found no router setting that lets the internet reach
  it.
- **Vendor support:** several different answers, and none settled it.
- **Rating:** Medium, provisional. I have no evidence that anything is exposed.
- **Plan:** move the hub to a separate network, so fewer devices can reach it. I
  will confirm the design in my home lab project.
- **Week 1:** the port was still open, as expected before the fix.
- **Target:** by the end of January 2027
- **Status:** open

### F-04: A router will get no more updates

- **Device:** household router
- **Owner:** household
- **Found:** the firmware is current, but no future updates are coming.
- **Why it matters:** a flaw found from now on would stay unfixed.
- **Rating:** Medium. I know of nothing wrong today, but the risk grows over
  time.
- **Plan:** replace it with one that supports WPA3 and separate networks, or
  sooner if a serious flaw is published.
- **Target:** within 12 months
- **Status:** open

## What this did not cover

- UDP ports, and TCP ports outside the 1,000 checked.
- Devices that were off, asleep or did not answer, including the printer and the
  computers.
- Whether smart devices are truly separated from the main network. They have
  their own Wi-Fi name, but my scan could still reach them, so I treat them as
  not separated.
