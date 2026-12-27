# Home hardening checklist

The baseline for fixing what I found. It assumes an ordinary home router, not
enterprise gear. The router items come first, because they protect everything
behind it. The numbers in parentheses are Security+ SY0-701 objectives.

## Results: December 19, 2026

**Fixed**

- UPnP turned off (F-01, mitigated; port 1900 was closed in the first weekly
  scan).
- USB sharing turned off (F-02, confirmed by a rescan).
- WPS turned off, and HTTPS turned on for the router's settings page.

**Already in place**

- A long, unique router password, and current firmware.
- No port forwarding, DMZ host or remote management.
- A Wi-Fi name that gives nothing away.
- Automatic updates on computers and phones.
- Default passwords changed on devices that have one.
- Disk encryption and firewalls on my laptops.
- A password manager, two-step verification on email, and backups with one copy
  offline or away from home.

**Accepted for now**

- WPA2 rather than WPA3, until the router is replaced.

**Open**

- Separate networks for smart devices (F-03).
- Replace the router (F-04).

**Still to check**

- The remaining items below. I will record them as I work through them. Some
  details stay in my private notes.

## The router

1. **Admin password:** replace the default with a long, unique one stored in a
   password manager. Change the admin username too if the router allows it (2.5,
   4.1).
2. **Firmware:** update it and turn on automatic updates. If the vendor no
   longer releases updates, plan to replace the router (2.3, unsupported
   software).
3. **Wi-Fi security:** WPA3, or WPA2/WPA3 mixed mode if an old device needs it,
   with a long passphrase. Turn off WPS (the push-button and PIN pairing
   feature), which is easier to attack than the passphrase (4.1).
4. **UPnP:** turn it off, so devices and apps cannot open port forwards on their
   own. If something stops working, forward only the one port it needs (2.2
   attack surface).
5. **Inbound exposure:** remove port forwards and any "DMZ host" setting you do
   not need. Turn off remote administration from the internet side and any cloud
   management you do not use (2.2, 2.5).
6. **IPv6:** if your provider gives you IPv6, check that the router's IPv6
   firewall blocks inbound connections. Devices may have public IPv6 addresses
   with no NAT in front of them.
7. **Unused router services:** turn off USB or file sharing, Telnet or SSH to
   the router, and media servers you do not use (2.5).
8. **Network name:** use a name that does not reveal the router model or your
   family name (5.6, OPSEC).
9. **Router account with your provider:** turn on MFA for your internet
   provider's account and app, if it has them (4.6).

## Segmentation

1. **Guest network:** put visitors on it, with access to the internet only.
2. **IoT network:** put smart TVs, speakers, cameras and appliances on a second
   guest network or an IoT network, if the router offers one, so a compromised
   device cannot reach your laptops (2.5, 3.2).
3. **Isolation settings:** turn on "client isolation" or "block access to the
   local network" for the guest and IoT networks, then test it: from a guest
   device, try to open the router admin page and a laptop's file share. Both
   should fail.
4. **Limits of a basic router:** see the segmentation note at the end.

## DNS

1. **DNS filtering:** point the router at a filtering DNS service, or run a DNS
   filter such as Pi-hole or AdGuard Home, so every device gets it through DHCP
   (4.5).

## Every device

1. **Updates:** automatic updates on for operating systems, browsers and apps.
   Replace devices that no longer get updates, or isolate them (2.3, 4.1).
2. **Default passwords:** change them on cameras, printers, NAS boxes and smart
   devices. Turn off remote-access features you do not use (2.2).
3. **Accounts:** a standard (non-admin) account for daily use on computers, and
   separate accounts for each person (least privilege, 4.6).
4. **Encryption and screen lock:** FileVault or BitLocker on, a short
   screen-lock timer and a PIN or password on every phone (1.4).
5. **Host firewall:** on for every laptop and desktop (2.5).

## Accounts and data

1. **Password manager:** long, unique passwords for every account (4.6).
2. **MFA:** on everywhere it is offered, starting with email, since email resets
   every other password. Use security keys or passkeys where you can (4.6).
3. **Backups:** 3-2-1, with one copy offline or offsite, and test a restore
   (3.4).

## Keep it that way

1. **Inventory:** keep the Step 2 inventory current (4.2).
2. **Monitoring:** turn on the router's new-device alerts if it has them, and
   keep running the Step 7 scans (4.4, 4.3).
3. **Review:** recheck this list every few months and after any new device or
   router change (4.1, maintain the baseline).

## Note: SSIDs versus real segmentation

A second network name (SSID) with its own password is a separate segment only if
it also has its own address range and rules that stop it reaching the others. A
consumer router's guest network usually does both for you: it is subnetting and
firewall rules, prebuilt. A second SSID that shares the main network's addresses
only gives it a different password. On enterprise or prosumer gear, each SSID is
tagged to its own VLAN and subnet, and firewall rules between the VLANs decide
what may talk to what. Keep to about three or four SSIDs, because each one adds
broadcast traffic that slows the Wi-Fi for everyone. Wired devices are segmented
with VLANs on switch ports instead.
