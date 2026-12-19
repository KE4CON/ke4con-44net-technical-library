# Adopting the Standard

*KE4CON Engineering Standard v1.5.0 — how a project comes under the standard, and where every project stands.*

> **In a nutshell.** Each project adopts the standard in one pull request: copy the standard in, add the
> CLAUDE.md section, start the changelog and findings ledger, add the CI checks, and write a short
> adoption audit of what still falls short. Nothing is rewritten just because it is old — gaps are
> recorded and closed one at a time.

---

## Adoption tiers

| Tier | For | Adopts |
|---|---|---|
| **Full** | Code projects that ship software | Everything: PRINCIPLES, QA, AUDIT-TRAIL, WORKFLOW, DOCUMENTATION, and the stack file (STACK-DOTNET.md for .NET projects). |
| **Light** | Document, reference and planning repositories | PRINCIPLES (P2, P3, P5, P11, P12, P13, P16, P17), AUDIT-TRAIL (changelog, decision records, commits/PRs), DOCUMENTATION, WORKFLOW §3 and §7. No code QA. |
| **None** | Forks of other people's projects, archived repositories, practice repositories | Nothing. Listed here so the choice is on record. |

## The adoption pull request (one per project)

**Only real projects.** Adopt the standard in a git repository that holds a project's code or documents —
never in an empty, scratch or test folder, a home folder or a downloads folder, even if a session there
offers to (one did, in an empty test folder, 2026-12-12).

1. **Adoption audit first.** Compare the project with each document here and write the gaps into
   `docs/internal/audit/FINDINGS.md` as an entry headed "Adoption audit — KE4CON Engineering Standard
   v1.x", one ☐ line per gap. Do not fix everything in this PR; fix what is quick and safe, record the rest.
2. **Copy the standard in.** From the project root:
   `python <path-to>/Engineering-Standards/scripts/sync_standard.py .`
   This writes `standards/` (the documents, stamped with the version). Never edit files in `standards/`.
3. **CLAUDE.md.** Add the section from `templates/CLAUDE-section.md` near the top. Then remove from the
   project's CLAUDE.md anything that now duplicates the standard, keeping only what is unique to the
   project (its scope decision, layers, phases, Verified/Unverified lists, decisions, packages).
4. **Audit trail files.** Add `docs/CHANGELOG.md` (from `templates/CHANGELOG.md`, starting with a summary
   of the project's history so far) and `docs/internal/audit/FINDINGS.md` (from
   `templates/FINDINGS-LEDGER.md`, with the project's audit hooks filled in).
5. **CI.** Add `templates/standard-check.yml` to `.github/workflows/`. Full-tier projects also get the
   docs drift guard job and the three-OS build-and-test job if they lack them.
6. **Repository hygiene.** `.gitattributes` from the template; `.gitignore` covers settings, secrets and any
   real device data.
7. **Register.** Update the project's row in the table below (in a PR to this repository).

## Keeping a project current

- Re-run `sync_standard.py` when the standard's version changes; the CI check warns when it is behind.
- A **minor** version: read the CHANGELOG entry and apply the new rule going forward.
- A **major** version: re-run the adoption audit against the changed rules.
- A project may add rules; it may not weaken one. If a rule truly cannot apply, record that as a decision
  in the project's CLAUDE.md with the reason.

## How the standard grows: from a project's lesson to everyone's rule

The standard is meant to grow. When a project needs a new test procedure, a new audit method, or learns a
new rule the hard way, it goes through three steps:

1. **Use it in the project first.** Write the new procedure or rule into the project — its CLAUDE.md, its
   test checklist, or a new audit method in its findings ledger — and record in the ledger what it found.
   A rule earns its place by catching something real.
2. **Mark it as a candidate.** In the project's findings ledger, add a line under
   **"Candidates for the standard"**: what the rule or method is, the incident or result that proved it,
   and why it would apply beyond this project. Not every project lesson is general — a one-device quirk
   stays in the project.
3. **Promote it by pull request to this repository.** Written for any project (what / why / how, citing
   the project and date it was learned on), with:
   - **a new audit method** → the next number in QA.md's catalog (**M13**, M14, …, never renumbering the
     old ones), placed in the right tier, with its row added to "How to pick methods";
   - **a new test procedure** → QA.md ("Keeping tests trustworthy" or the gates), or WORKFLOW.md if it is a
     process step such as a hardware session;
   - **a new principle** → the next number in PRINCIPLES.md (**P17**, …), and a one-line summary in
     ESSENTIALS.md;
   - **a new audit-trail record** → AUDIT-TRAIL.md, with a template in `templates/`;
   - a **minor** version bump and a CHANGELOG entry naming the project the lesson came from.

   Then every project picks it up on its next sync (the CI check flags that a new version exists), and the
   originating project replaces its local copy of the rule with a pointer to the standard.

A change to an *existing* rule follows the same path. Relaxing or removing a rule is a **major** version and
needs the reason written down (PRINCIPLES.md, P12).

## Project register

| Project | Visibility | Tier | Status | Notes |
|---|---|---|---|---|
| IcomRigControl | public | Full | 1.5.0 sync planned 2026-12-19.  ◐ Registered 1.2.2 (2026-12-12, Pass 1); adoption audit done and fixed (PRs #167–#177) — Verified/Unverified lists and remaining ☐ items open | Source of most rules. Web manuals live (its reader is the model for `templates/build_reader.py`; it still has its own older colors until it adopts the template). |
| SdsStudio | public | Full | ☑ Adopted 1.0.1 (2026-12-12, PR #4); synced 1.2.2 (2026-12-12) | First adopter. Open items from its adoption audit are in its `docs/internal/audit/FINDINGS.md`. |
| FieldCommand-IMS | public | Full | 1.5.0 sync planned 2026-12-19.  ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | |
| OpenTrack | public | Full | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Its Installation and Programming Guides are the house models. |
| APRS-Command | public | Full | 1.5.0 sync planned 2026-12-19.  ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Its current User Manual is the depth benchmark and the source of the Look B house style; has transmit-safety gates (P8). |
| ActivationPlanner | public | Full | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | |
| Kestrel-Transceiver | public | Full | ◐ Registered 1.2.2 (copied from Kestrel-Archive 2026-12-12) — adoption audit pending | Fresh public copy without history; third-party vendor files left out, with notes saying where to download them. Multi-board hardware project; the incident behind P1 ("Rule #1", order of work). Hardware-heavy: P1 and P2 apply to schematics and layouts as much as code. Its build log is its existing audit trail. |
| WoodstockWx | private | Full | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Default branch is `master`. Private by the owner's choice: its manuals are not published. |
| AI-Server | public | Full | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Had no CLAUDE.md before. |
| ESV-IDSS-Briefing | private | Full | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Had no CLAUDE.md before. |
| HSEEP-Exercise-Planner | public | Full | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | |
| EMS-Guidelines | private (manuals public) | Light | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Document repository. Code stays private; its manuals are to be published through the shared public manuals repository (DOCUMENTATION.md). |
| ke4con-44net-technical-library | public | Light | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Reference library. |
| IPEMA-IMT-ICS | private | Light | ◐ Registered 1.2.2 (2026-12-12, Pass 1) — adoption audit pending | Had no CLAUDE.md before. |
| Kestrel-Archive | private | None | — | The original Kestrel repository with its full history and vendor files; superseded by Kestrel-Transceiver. |
| T41 | public (fork) | None | — | Fork of another project. |
| CrossPlatformAPRS | public (archived) | None | — | Archived; superseded by APRS-Command. |
| Learning-VS-Code-and-C-sharp | private | None | — | Practice repository. |
| Engineering-Standards | public | — | — | This repository. |

Status key: ☑ adopted (adoption audit done) · ◐ registered (Pass 1: `standards/` copy, CLAUDE.md import, changelog, findings ledger and version check added; adoption audit still to do) · ☐ not started.
Tiers for the projects not yet examined are provisional; each adoption audit confirms or changes them.
