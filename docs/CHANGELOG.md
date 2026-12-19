# ke4con-44net-technical-library — Change Log

A running list of changes, newest first, so you can see at a glance what was done and when. Each entry
notes the pull request (PR) it landed in, so it can always be traced back in the git history.
(KE4CON Engineering Standard — `standards/AUDIT-TRAIL.md`, §1.)

---

## 2026-12-19 — Engineering foundation

- Align Codex and Claude with the Light tier. Record review gaps and the proposed recovery exercise in the findings ledger. No runtime changes.

## 2026-12-19 — Emergency operations

- Sync KE4CON 1.5.0 for Claude and Codex. P17 review remains open. No operator trial is claimed.

## 2026-12-14

- **Engineering Standard 1.4.1 (PR #9).** Updated the shared rules from 1.2.2. Before proposing a change, check prior decisions, corrections and commitments. Explain what changed and keep the approved choice until the owner agrees to a replacement.

## 2026-12-13

### The build plan as a printable PDF (PR #8)

- The home station and 44Net lab build plan is now also a Word document and a printable PDF in the house
  style, beside the plan in `docs/internal/planning/`. They are made from the plan itself by
  `build_home_plan.py`, so they always match it. The network diagram was redrawn narrower so it fits the
  page.

### The home station and 44Net lab build plan, written down (PR #7)

- A new planning page records what was decided for the home station and the 44Net lab, what is owned
  and what still has to be bought, and the order to build it in. Nothing is built yet: the 44Net plan
  was written at the previous house and never put in place. The Beelink EQi12 is chosen as the 44Net
  router and firewall. The FieldCommand field kit is a separate thing and is left out.

---

## 2026-12-12

### Adopted the KE4CON Engineering Standard 1.2.2 — registration (Pass 1)

This project now follows the KE4CON Engineering Standard: a copy is in `standards/`, CLAUDE.md imports its one-page summary, and a weekly check warns when the copy falls behind. Nothing in the project's code or documents changed. The adoption audit (comparing the project with every part of the standard and fixing the gaps) follows in later pull requests; its findings go in `docs/internal/audit/FINDINGS.md`.

---

## History before the changelog

To be summarized during the adoption audit from the git history and the project's own notes.
