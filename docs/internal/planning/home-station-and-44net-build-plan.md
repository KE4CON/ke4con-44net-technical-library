# Home station and 44Net lab — build plan

> Written 2026-12-13 from the owner's answers and his earlier planning notes. **Nothing on this page
> is built yet.** It records what was decided, what has to be bought, and the order to build it in,
> so the plan survives between sessions. Update the status column as each step is done.
>
> This repository is public. The 44Net lab is described in full because 44Net addresses are public
> by design. The house side names the equipment only — no internal addresses, no keys, no street
> address. WireGuard keys and passwords never go in this repository.

## Where this came from

- A network build guide for the new house, made in a Claude session in September 2026 (a private
  Claude page, "network build guide"), which in turn used the owner's earlier **44Net Build Guide**
  ("six 44Net PDFs"). That plan was written at the previous house and **never implemented**; the
  owner then moved, so it is being built at the new house instead (owner, 2026-12-13).
- The AI-Server repository (house server: local AI + OpenTrack on Ubuntu Server) and OpenTrack's AI
  plan (`docs/planning/OpenTrack_AI_Assist_Plan.md` in OpenTrack).
- **Out of scope:** the FieldCommand IMS field kit. It runs on its own Raspberry Pis, already boxed
  up, and is a separate thing from the home station (owner, 2026-12-13). Its 44Net gateway Pi is
  part of that kit, not of this plan.

## The design (decided)

```
Internet ── cable modem ── house router ── HOUSE NETWORK
                                 │           Wi-Fi (home, IoT, guest), house switch,
                                 │           NAS, PCs, TV, house server (BOSGAME)
                                 │
                            BEELINK EQi12  ← 44Net router + firewall; the ONLY door between the zones
                                 │          WireGuard tunnel out to 44Net Connect
                                 │
                            44NET LAB (44.27.30.104/29), its own switch
                              .105  Beelink, lab-side port (lab gateway)
                              .106  Pi 5 — Docker lab server
                              .107  Pi 5 — Direwolf, APRS, packet, Winlink
                              .108  Pi 5 — AllStarLink
                              .109  Pi 5 — OpenWebRX (web SDR)
                              .110  spare
```

- The house cannot reach the lab, and the lab cannot reach the house. The house router gets **no**
  route or port forward for 44Net; the Beelink's firewall (nftables) blocks lab-to-house traffic.
- The tunnel dials **out** to 44Net Connect, so the house router needs no port forwarding.
- Tunnel address **44.27.136.13**. 44Net Connect endpoint in the old notes: `44.27.224.1:44005` —
  **unverified**: confirm it, and the setup steps, in the 44Net Connect portal when building; the
  service may have changed since the notes were written.

## Equipment

| Item | Role | Status (2026-12-13) |
|---|---|---|
| Beelink EQi12 mini PC | 44Net router + firewall (two 1 GbE ports, Realtek RTL8111H) | Owned. Currently Windows; needs Ubuntu Server (erases both drives — check the D: drive first). **Decided 2026-12-13.** |
| BOSGAME P2 Plus mini PC | House server: AI-Server (local AI) + OpenTrack, Ubuntu Server 26.04 | Owned; not yet set up |
| Synology DS220j NAS (WD Red 4 TB) | House storage; nightly backup target for the house server | Owned; not yet set up. One or two drives: to check |
| Cable modem (ARRIS S33), house router (ASUS RT-BE58U), two Netgear GS308E switches | House network; one switch for the house, one for the lab | Chosen in the September plan; **house network not built yet** |
| 4 × Raspberry Pi 5 | 44Net lab services (table above) | **Not bought yet** |
| Storage for the Pis | Name-brand "high endurance" A2 microSD cards, 32–64 GB, one per Pi; a backup image of each card once set up; optional log2ram to cut card writes | **No SSDs to start** (owner, 2026-12-13). The Docker lab server (.106) is the only likely SSD upgrade, if it gets heavy use — Docker writes constantly. |
| UPS | Keeps modem, router, Beelink and switches up through short outages | Recommended in the September plan |

Why the Beelink: the job is routing for a handful of devices, one WireGuard tunnel and a firewall —
light work for any 12th-generation Intel Core processor; it has the two Ethernet ports the design
needs; 1 GbE is not a limit, since lab traffic goes through the tunnel. (Beelink's specification
pages and independent reviews agree on the dual 1 GbE ports; checked 2026-12-13.)

## Build order

Each step depends on the one before it, so do them in order (standard P1).

| # | Step | Status |
|---|---|---|
| 1 | **House network** — modem activated, router set up, Wi-Fi (home / IoT / guest), house switch, NAS. Follow the September network build guide's phases 0–5 and 7. | ☐ |
| 2 | **House server (BOSGAME)** — Ubuntu Server 26.04, then AI-Server's one-command `setup.sh` (local AI + OpenTrack; OpenTrack on port 7575), then the nightly backup copy to the NAS. | ☐ |
| 3 | **Beelink → Ubuntu Server.** Check the D: drive first. Confirm both Ethernet ports appear (`ip -br link`) and note their names. | ☐ |
| 4 | **New WireGuard keys.** The September plan says the old private and preshared keys were exposed in a chat, so they must not be used. Generate new ones and register the new public key with 44Net Connect. Keys stay on the Beelink only. | ☐ |
| 5 | **Beelink as router + firewall** — WAN port on the house network, lab port on the lab switch with 44.27.30.105; nftables input + forward rules (lab-to-house drop; only established/related in from the WAN); `PersistentKeepalive = 25` on the tunnel peer. Bring the tunnel up. | ☐ |
| 6 | **Test with one device** on the lab switch before buying all four Pis: it reaches the internet through the tunnel, gets no answer from the house, and the house gets no answer from it. | ☐ |
| 7 | **Buy and add the Pis one at a time**, most-wanted service first, each tested before the next. | ☐ |

## Still open

- Which lab service comes first (Docker server, APRS/packet/Winlink, AllStarLink or OpenWebRX).
- The **K9ESV club Pi** in the September plan (on the house network, with its own tunnel under the
  club's 44Net account): does it exist, and is it still part of the plan?
- **ke4con.net and 44Net:** the owner mentioned using ke4con.net for "44Net Connect"; how (if at all)
  the website relates to the lab is not decided.
- ~~Pull request #5 (AROC Dashboard)~~ — **settled 2026-12-13:** it was written for a FortiGate
  firewall, a Cisco SG300 switch and an HP server with Proxmox; the owner has none of these, so the PR
  was closed (its branch is kept in case a status board is wanted later).
